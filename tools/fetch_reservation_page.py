import requests
from bs4 import BeautifulSoup


def fetch_html(url):
    # URL에 GET 요청을 보냅니다.
    response = requests.get(url)

    # 응답 상태 코드를 확인합니다.
    if response.status_code == 200:
        # 응답 본문을 HTML로 파싱합니다.
        soup = BeautifulSoup(response.content, 'html.parser')
        return soup.prettify()  # HTML을 예쁘게 출력합니다.
    else:
        return f"Error: Unable to fetch the page. Status code: {response.status_code}"


# URL을 입력합니다.
url = "https://ins2.inha.ac.kr/ITIS/ADM/SS/SS_04002/UseSearch_Pop.aspx?EquipCode="
html_content = fetch_html(url)

# HTML 콘텐츠를 출력합니다.
print(html_content)
