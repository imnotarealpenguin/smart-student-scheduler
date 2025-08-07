# scripts/generate_schedule.py

"""
Simulates a GPT-generated weekly study schedule based on a user's input.
This is a placeholder script for the Smart Student Scheduler project.
"""

# Sample input prompt (normally user would fill this out)
sample_prompt = """
I have the following:
- Physics exam on Friday
- 3 math problem sets due Wednesday
- Philosophy essay due next Tuesday

I can study:
- Mon to Fri: 6pm to 10pm
- Sat/Sun: 10am to 5pm

I prefer studying Math first and Philosophy last. Add breaks and help me avoid burnout.
"""

# Fake GPT-4 style output
fake_gpt_response = """
📅 Weekly Study Plan

🗓️ Monday
- 6:00pm – 7:30pm: Math problem sets
- 7:30pm – 7:45pm: Break
- 7:45pm – 9:00pm: Physics review

🗓️ Tuesday
- 6:00pm – 8:00pm: Math problem sets
- 8:00pm – 8:15pm: Break
- 8:15pm – 10:00pm: Philosophy reading

🗓️ Wednesday
- 6:00pm – 7:30pm: Finalize math sets
- 7:30pm – 9:30pm: Physics exam prep

🗓️ Thursday
- 6:00pm – 9:00pm: Physics exam prep (final round)
- 9:00pm – 10:00pm: Light philosophy review

🗓️ Friday
- 6:00pm – 9:00pm: Post-exam review or break

🗓️ Saturday
- 10:00am – 12:00pm: Philosophy essay outline
- 12:00pm – 1:00pm: Break
- 1:00pm – 4:00pm: Write essay

🗓️ Sunday
- 10:00am – 12:00pm: Finish philosophy essay
- 12:00pm – 1:00pm: Break
- 1:00pm – 4:00pm: Weekly review + rest

🧠 Notes:
- Stay hydrated and don’t skip breaks!
- Sunday is for planning the next week.
"""

# Print simulated output
print(fake_gpt_response)
