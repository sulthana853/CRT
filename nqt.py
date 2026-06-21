def productivity_report(activities):
    count = {}
for activity in activities:
    name,task = activity.split()
    name = name.lower()
if name in count:
    count[name] += 1
else:
    count [name] = 1
