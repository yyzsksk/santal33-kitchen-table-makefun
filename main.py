import os

ENTRY = """Dry Sandalwood, Soft Leather - beginner Santal 33-style perfume, 100g batch
Base: sandalwood oil 7.5g, cedarwood oil 3.0g, leather accord 2.5g, ambrox accord 2.0g.
Heart: iris accord 2.0g, violet accord 1.5g, papyrus accord 1.0g. Top: cardamom oil 0.5g.
Carrier: perfumer's alcohol 80.0g. Total: 20.0g scent oils + 80.0g alcohol = 100.0g.
1. Put a clean glass bottle on a 0.1g scale, tare it, and weigh in the base oils, then the heart oils, then the cardamom, taring between each; swirl 30 seconds.
2. Add the alcohol, cap tightly, shake gently for 1 minute, and label with the date.
3. Cure in a dark cupboard for 4 weeks: shake daily in week 1, then twice a week. Sniff a paper strip weekly; if cloudy after week 4, pass once through a paper coffee filter.
4. Rest 2 days, then decant into a spray bottle.
Safety: patch-test first - dab a little inside your elbow and wait 24 hours; do not use if red, itchy or sore. Keep away from eyes, children and flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
