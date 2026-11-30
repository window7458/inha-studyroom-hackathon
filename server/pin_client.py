import requests

# 사용자가 입력할 PIN 번호
building = input("Building: ")
input_pin = input("Enter the PIN: ")

# 서버로 POST 요청을 보냄
data = {'building': building, 'pin': input_pin}
response = requests.post('http://127.0.0.1:5000/validate_pin', json=data)

# 서버 응답 출력
print(response.json())
