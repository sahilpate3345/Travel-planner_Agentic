from crewai import Task

def location_task(agent, from_city, destination_city, date_from, date_to):
    return Task(
        description=f"""
Provide travel-related information:
- Accommodation options
- Cost of living
- Visa requirements
- Transportation
- Weather forecast
- Local events

Traveling from: {from_city}
Destination: {destination_city}
Arrival Date: {date_from}
Departure Date: {date_to}

Respond in French ONLY if the destination country is France.
""",
        expected_output="Detailed markdown report with travel information.",
        agent=agent,
        output_file="city_report.md"
    )


def guide_task(agent, destination_city, interests, date_from, date_to):
    return Task(
        description=f"""
Create a city guide including:
- Attractions
- Food recommendations
- Cultural experiences
- Events during stay

Destination: {destination_city}
User interests: {interests}
Arrival Date: {date_from}
Departure Date: {date_to}
""",
        expected_output="Markdown guide with attractions and food spots.",
        agent=agent,
        output_file="guide_report.md"
    )


def planner_task(agent, context, destination_city, interests, date_from, date_to):
    return Task(
        description=f"""
Combine all gathered information into a complete travel itinerary.

Include:
1. City introduction (4 paragraphs)
2. Day-wise itinerary with time slots
3. Estimated expenses
4. Travel tips

Destination: {destination_city}
Interests: {interests}
Arrival Date: {date_from}
Departure Date: {date_to}
""",
        expected_output="Well-structured markdown travel itinerary.",
        context=context,
        agent=agent,
        output_file="travel_plan.md"
    )
