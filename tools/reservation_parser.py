import sys

import pandas as pd

# 포털에서 내려받은 시설예약 현황 CSV
file_path = sys.argv[1]

# CSV 파일 로드
data = pd.read_csv(file_path)

# 필요한 열 추출
dates = data.iloc[3, 1:].values
dates = [date for date in dates if pd.notnull(date)]

# 데이터 정리
reservations = {}
for date in dates:
    reservations[date] = []

# 각 열의 데이터 추출
for i in range(5, len(data)):
    row = data.iloc[i, 1:].values
    for j, date in enumerate(dates):
        if pd.notnull(row[j]):
            reservations[date].append(row[j])

# 데이터프레임 생성
reservation_df = pd.DataFrame(dict([(k, pd.Series(v)) for k, v in reservations.items()]))

print(reservation_df)
