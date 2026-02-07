import streamlit as st
from crewai import Crew, Process

from travel_agents.agents import (
    location_expert,
    guide_expert,
    planner_expert
)
from travel_tasks.tasks import (
    location_task,
    guide_task,
    planner_task
)

st.set_page_config(page_title="AI Travel Planner", layout="wide")

st.title("🌍 AI-Powered Trip Planner")

st.markdown("""
Plan your trip with **AI agents** that handle:
- Logistics & budget 💰
- Attractions & food 🍕
- Complete itinerary 📅
""")

from_city = st.text_input("From City", "India")
destination_city = st.text_input("Destination City", "Rome")
date_from = st.date_input("Departure Date")
date_to = st.date_input("Return Date")
interests = st.text_area("Your Interests (comma separated)", "sightseeing, good food")

if st.button("🚀 Generate Travel Plan"):
    with st.spinner("AI agents are working..."):
        date_from = date_from.isoformat()
        date_to = date_to.isoformat()
        interests_list = [i.strip() for i in interests.split(",")]

        loc_task = location_task(
            location_expert,
            from_city,
            destination_city,
            date_from,
            date_to
        )

        guid_task = guide_task(
            guide_expert,
            destination_city,
            interests_list,
            date_from,
            date_to
        )

        plan_task = planner_task(
            planner_expert,
            context=[loc_task, guid_task],
            destination_city=destination_city,
            interests=interests_list,
            date_from=date_from,
            date_to=date_to
        )

        crew = Crew(
            agents=[location_expert, guide_expert, planner_expert],
            tasks=[loc_task, guid_task, plan_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()
        final_output = result.tasks_output[-1].raw

        st.subheader("✅ Your Travel Plan")
        st.markdown(final_output)

        st.download_button(
            "📥 Download Plan",
            final_output,
            file_name=f"Travel_Plan_{destination_city}.md",
            mime="text/markdown"
        )
