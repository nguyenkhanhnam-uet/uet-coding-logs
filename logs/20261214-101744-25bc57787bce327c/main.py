def sum_scores_by_course(records):
   tongdiem = {}
  for course, score in records:
    if course in tongdiem:
      tongdiem[course] += score
    else:
      tongdiem[course] = score
  return tongdiem