# 파이썬에 oop를 적용해보자
# OOP 객체 지향 프로그래밍, Object-Oriented Programming
# 는 현실 세계의 '객체' 개념을 기반으로 데이터를 속성(데이터)과
# 행위(메서드)로 묶어 관리하고
# 객체 간 상호작용을 통해 프로그램을 설계하는 프로그래밍 패러다임으로
# 코드 재사용, 유지보수 용이성, 가독성 향상 등의 장점이 있으며
# 캡슐화, 상속, 다형성 등의 핵심 원칙을 가집니다.
#1. 캡슐화(Encapsulation)
# 데이터와 기능을 하나의 객체 안에 묶음
# 예: Member 객체 안에 id, pw, name, role + 로그인/정보수정 기능

# 2.상속(Inheritance)
# 기존 클래스를 물려받아서 새로운 클래스 생성
# 예: AdminMember(Member) → 관리자 회원 클래스

# 3.다형성(Polymorphism)
#같은 이름의 메서드라도 객체마다 다르게 동작
# 예: draw() → 원, 사각형, 삼각형 각각 다르게 그림

# 4.추상화(Abstraction)
# 복잡한 내부 구현 숨기고 필요한 기능만 제공
#예: 로그인 기능 → 내부 비밀번호 비교는 숨김, 그냥 login() 호출

# 지금까지는 2차원 배열을 이용해서 인덱스로 데이터에 접근을 하는데,
# [0] 이곳에 무엇이 들어있는지 암기를 하고 [4]는 무엇이 들어갈지? 알았어야함
# 메모장의 1줄로 되어있는 자료를 클래스로 만들면
# Member.name / Member.id /Member.pw 등으로 접근할 수 있다

# Member.py는 개인의 객체 -> 변수와 게터 (나오는 값 처리)/세터 (입력값 처리) 등을 담당함
# MemberService.py 는 CRUD용 메서드들이 들어있는 모듈
# main.py는 주 실행 코드

from MemberService import MemberService
# 외부파일(=모듈)을 가져와라 클래스 연결
# MemberService.py 파일 안에 있는 MemberService를 가져오겠다

app = MemberService() # 회원서비스 클래스를 app이라는 변수에 연결
app.run() # app 변수에 연결된 클래스 안에 run()메서드를 실행함



