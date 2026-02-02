# 세션에서 db 접속도 관리하자!!!
# 현재 세션으로 상태관리를 하는데 차후에
# 프론트를 배우면 웹브라우져에서 세션을 처리한다.
# html + css + js : w3c라고 부른다. 웹표준!!!
# html(웹 페이지 구조/내용) css(디자인/스타일) js(동적 기능/인터랙션) w3c 웹 표준을 만드는 국제 단체
# 차후에는 이곳이 db관리하는 connection 영역이 될 것이다.
# def = 반복되는 코드를 묶어서 이름을 붙이고, 필요할 때 실행할 수 있게 만드는 도구
# 파이참에도 db를 관리하는 메뉴가 있다.
# 오른쪽 버튼에 db 선택함 -> mysql 워크벤치 대타용
# session = 로그인한 상태를 기억하는 메모리
import pymysql # pip install pymysql 터미널 설치 필수

class Session:

    login_member = None

    @staticmethod
    def get_connection(): # 데이터베이스에 연결용 코드
        print("get_connection()메서드 호출 - mysql에 접속됩니다.")

        return pymysql.connect(
            host='localhost',
            user='mbc',
            password='1234',  # 본인의 비밀번호로 변경
            db='lms',
            charset='utf8mb4', # 문자 인코딩 방식
            cursorclass=pymysql.cursors.DictCursor # cursorclass : 커서를 만들 때, SQL 결과를 어떤 형태로 받을지 정하는 옵션
            # dict 타입으로 처리함 (딕셔너리타입 k : v )
        )

    @classmethod
    def login(cls, member): #  MemberService에서 로그인시 객체를 담아놈
        cls.login_member = member

    @classmethod
    def logout(cls):  # 로그아웃 기능 (세션에 있는 객체를 None 처리함)
        cls.login_member = None

    @classmethod
    def is_login(cls): # 로그인 상태를 확인
        return cls.login_member is not None
        # 로그인 했으면 True / None False

    # 추가: 권한 체크 메서드 (서비스 계층에서 사용됨)
    @classmethod
    def is_admin(cls):  # 로그인한 객체가 admin이냐??
        return cls.is_login() and cls.login_member.role == "admin"
        #     로그인 했고 role이 admin이면 True / None False

    @classmethod
    def is_manager(cls):
        # 매니저이거나 어드민이면 참 (보통 어드민이 매니저 권한을 포함함)
        return cls.is_login() and cls.login_member.role in ("manager", "admin")