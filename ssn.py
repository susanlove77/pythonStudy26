# 주민번호를 입력 받아 생년월일 남녀 구분을 하는 코드
# input()함수를 사용하면 콘솔로 데이터를 넣을 수 있다.
# 처리0 : 주민번호입력검증 -> 14글자인지 봐야함 7번째에 -유무
# 처리1 : 생년월일을 추출! -> 1,2,5,6 1900년생, 나머지 2000년생
# 처리2 : 주민번호 8번째 글자를 추출 -> 남여 구분
# 처리3 : 9~10번째 글자를 추출 -> 출생지역

print("주민번호를 입력하세요!(-포함 14글자)")
ssn = input(">>>") #0123456789
#입력된 주민번호 검증 코드
if len(ssn)==14 : #키보드로 입력된 문자열이 14자 인지 보기
    print("14자 입력이 확인되었습니다.")
else:
    print("주민번호 14자가 입력되지 않았습니다.")
    exit(0) #강제종료 됨

if ssn[6]=="-":
      print("주민번호 7번째 구문자 인식완료")
else:
    print("주민번호 7번째 구문자가 입력되지 않았습니다")
    print("프로그램을 처음부터 다시 실행하세요")
    exit(0) #강제 종료 됨!

    #주민번호 앞 6자리를 생년월읠로 추출 -> 1,2,5,6 1900년생
    #나머지는 2000년생
print("입력된주민번호: " + ssn)
year = ssn[0:2] # 생년
month = ssn[2:4] # 생월
day= ssn[4:6] # 생일

fullYear =  " " #if 안쪽에서 변수를 만들면 버그가 생길 수 있다.
# " " null 처리용
if ssn[7] in["1","2","5","6"] :
    fullYear = "19"+year
else :
    fullYear = "20"+year

print("귀하의 생년은 : " + fullYear + "년생 입니다.")

# 나이 계산 해보기 !
age = 2026-int(fullYear)
print("귀하의 나이는" +str(age) +"세 입니다")
# print는 문자열 + 숫자로 출력 오류가 발생
# 문자열로 변환 (강제타입변환) -> str(age)
# 주민번호 8번째 숫자가 1,3,5,7 이면 남자! 나머지 여자!
gender = "" # 성별 null 변수 선언
if ssn[7] in ["1","3","5","7"]:
   gender = "남성"
elif ssn[7] == "9" :
    gender = "외계인"
else :
    gender = "여성"
print("귀하는" + gender + "로 판단됩니다.")



# 8~9번째
# 서울 00-08 부산 09-12 인천 13-15
# 경기 16-25 강원 26-34 충청 35-47
# 전라 48-66 경상 67- 91 제주 92-95 로 표가 있다.

#local = "" #출생지를 판단하는 문자열
#ssnLocal = ssn[8:10] # 출생지 코드가 추출
inputSsn = "120604-4345678"
type(inputSsn)
local = "" #출생지를 판단하는 문자열
ssnLocal = ssn[8:10] # 출생지 코드가 추출

if int(ssnLocal) <=8 :
   local = "서울"
elif int(ssnLocal) <=12:
  local = "부산"

print("귀하의 출생지는" + local + "입니다.")

year = inputSsn[0:2]
month = inputSsn[2:4]
day= inputSsn[4:6]
print("귀하의 생년은" + year + "년")
print("귀하의 생월은" + month+ "월")
print("귀하의 생일은" + day + "일 입니다.")

if ssnNumber % 2 == 1 : #숫자로된 성별을 2로 나눈 나머지가 1?
    sex = "남자"
else:
    sex = "여자"

print(sex)
