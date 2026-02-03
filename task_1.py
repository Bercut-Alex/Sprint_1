time = '1h 45m,360s,25m,30m 120s,2h 60s'

total_time = 0

for i in time.replace(',', ' ').split():
    if 'h' in i:
       total_time += int(i[:-1]) * 60
    elif 's' in i:
        total_time += int(i[:-1]) / 60
    else: 
        total_time += int(i[:-1])

print(int(total_time))

      