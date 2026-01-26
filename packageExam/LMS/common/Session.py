# 로그인 상태 관리 클래스
# 현재 로그인한 회원(Member 객체)을 보관
# 전역변수 대신 객체로 돌려씀
# 로그인, 로그아웃, 로그인여부, 관리자인지..

# 이곳은 객체가 돌아다녀야 됨 -> @classmethod 처리 필수

class Session:
    # def__init__(self) 필요없음!
    # cls로 Member를 활용하기 때문에

    login_member = None #현재 로그인한 객체
    # 로그인을 했으면 login_member = Member()
    # 로그아웃 했으면 login_member = None

    @classmethod #cls와 세트로 구현  # @classmethod: 인스턴스(self)가 아니라 클래스(cls)를 다루는 메서드
    def login(cls, member): #Session.login(member) (클래스 자신, 로그인한 사용자 객체) -> 누가 로그인했는지 클래스에 기록
        # 로그인을 성공하면 @staticmethod로 만들면 객체를 클래스로 변환
        cls.login_member = member
        cls.cart = []
    @classmethod
    def logout(cls): #Session.logout()
        cls.login_member = None
        cls.cart = []
    @classmethod
    def is_login(cls):
        # 로그인 상태인지?확인
        return cls.login_member is not None # 현재 로그인한 사용자 값이 있으면 True, 없으면 False
        # cls : Member 객체      None 아니면 True

    @classmethod
    def is_admin(cls):
        # 현재 admin 인지?
        return cls.is_login() and cls.login_member.is_admin()
        #           True      and      Member().is_admin()
        #                                    True
        #                     and는 둘다 True = True 처리함

    # cls.is_login(): 로그인한 사람이 있는지 먼저 확인 없으면 False
    # cls.login_member.is_admin() :  로그인한 사용자 객체의 is_admin() 메서드 호출 관리자면 True
    # and 앞이 False면 뒤는 아예 실행 안 됨

    @classmethod
    def is_manger(cls):
        # 현재 admin인지?
        return cls.is_login() and cls.login_member.is_manger()
        #            True     and      Member().is_admin()
        #                                      True
        #                     and는 둘다 True = True 처리함