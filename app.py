resume = open("resume.txt").read().lower()
jd = open("jd.txt").read().lower()

print("RESUME:")
print(resume)

print("\nJD:")
print(jd)

resume_words = set(resume.split())
jd_words = set(jd.split())

matches = resume_words.intersection(jd_words)

print("\nMatched Keywords")
print(matches)