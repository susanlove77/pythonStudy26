# oop 기반의 Member 객체용 # oop: 데이터(이름,나이..) + 기능(로그인, 회원 정보 수정..)
# 커서(cursor) = 파이썬 프로그램과 DB 사이에서 SQL을 전달하고 결과를 가져오는 “중간 창구”
# DictCursor : 컬럼(표에 가로줄) 이름을 키(key)로 사용해서 값을 바로 꺼낼 수 있음
# bool() = 어떤 값이 참(True)인지 거짓(False)인지 판단해서 True/False로 바꿔주는 함수
class Member:

    def __init__(self, id, uid, pw, name, role="user", active=True):
        self.id = id  # DB의 PK(기본키) -> AUTO_INCREMENT 자동번호 생성 /새 레코드 추가 시 DB가 자동으로 숫자를 1씩 증가시켜 ID를 만들어 주는 기능”
        self.uid = uid  # 아이디
        self.pw = pw  # 비밀번호
        self.name = name  # 이름
        self.role = role  # 권한
        self.active = active  # 활성화 여부
        # 사용법
        # member = Member("kkw","1234","김기원","user")
        # Member객체를 member변수에 넣음

    @classmethod # self대신 cls라는 객체를 사용 (주소대신 객체)
    def from_db(cls, row: dict):
        #            row : dict(타입 명시) 힌트 /SQL 실행 결과 한 줄(row)을 딕셔너리(dictionary) 형태로 받는다는 의미
        """
        DictCursor로부터 전달받은 딕셔너리 데이터를 Member 객체로 변환합니다.
        """
        if not row:  # cls로 전달된 값이 없으면
            return None # 데이터가 없으면 함수 실행을 종료하고, 아무 값도 반환하지 않음(None 반환)

        return cls( # db에 있는 정보를 dict 타입으로 받아와 id에 넣음
            id=row.get('id'),  # id : 2
            uid=row.get('uid'), # uid : kkw
            pw=row.get('password'),  # password : 1111
            name=row.get('name'),    # name : 김기원
            role=row.get('role'),    # role : admin
            active=bool(row.get('active')) # active : 1 -> True
        )

    def is_admin(self):   # role이 admin 인지 확인하는 메서드
        return self.role == "admin"

    def __str__(self): # member객체를 문자열로 출력할 때 사용(테스트용)
        return f"{self.name}({self.uid}:{self.pw}) [{self.role} ]"