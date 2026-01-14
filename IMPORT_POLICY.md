```
Python 에서 import/from ... import ... 구문을 올바르게 작성하기 위한 구조와 관례
```

1. 기본 문법 형태
  전체 모듈 가져오기
    import package.module  
    import package.subpackage.module  
    import module  # sys.path 내 모듈
  모듈 내 심볼(함수, 클래스, 변수 등)만 가져오기
    from package import module  
    from package.module import ClassName, function_name, CONSTANT
  별칭(alias) 부여
    import package.module as mod  
    from package.module import ClassName as C, function_name as fn
  패키지 초기화시 __init__.py에 노출된 심볼 가져오기
    from package import exposed_symbol

2. 권장 패턴 vs 지양 패턴
  권장: 필요한 이름만 명시적으로 가져오기, 또는 모듈 단위로 가져와 네임스페이스를 구분.
    from math import sqrt, ceil  
    import json  
    import pandas as pd  # 널리 쓰이는 약어만 alias
  지양: from module import * (이름 충돌/가독성 저하, 타입 힌트·정적 분석 방해).
  지양: 과도한 alias 남용(의미 불명). 표준 약어만 사용: np, pd, plt, sns, tf, pd 등.

3. 임포트 순서(PEP 8 권장)
  1) 표준 라이브러리
  2) 서드파티 패키지
  3) 로컬 애플리케이션/라이브러리
  각 그룹 사이에 빈 줄 1줄.
    import os
    import sys
    
    import requests
    import numpy as np
    
    from myapp.utils 
    import slugifyfrom .helpers import calc_something

4. 정렬과 포매팅
  한 줄이 너무 길면 괄호로 감싸 다중 행 분리.
  알파벳 순 정렬을 권장(필수는 아님). isort 같은 툴 사용 권장.
  from package.module import (    
    ClassA,    
    ClassB,    
    function_a,    
    function_b,
  )
  여러 이름을 한 줄에 나열 시, 79~99자 내로 조절.
  import package.module 과 from package import module는 섞어 쓰지 말고, 그룹화 후 개행.

5. 네임스페이스와 사용 시점
  모듈 전체 import: import module → 사용 시 module.name으로 명확한 출처 표시. 충돌 회피·가독성 ↑.
  심볼 import: from module import name → 사용 시 name 바로 사용. 빈번하게 쓰는 소수의 심볼에 적합.
  alias: 이름이 길거나 관용 약어가 있는 경우만 사용.
    import numpy as np  
    from collections import defaultdict as dd
  런타임 조건부 import: 성능/의존성 문제 시 함수 내부에서 import 가능하나, 순환참조·가독성 주의.

6. 상대/절대 import
  절대 import(권장): 프로젝트 루트 기준 경로.
    from myproject.pkg.module import ClassA
  상대 import: 패키지 내부에서만 사용(., ..).
    from .utils import helper  
    from ..common import constants
  상대 import는 패키지 컨텍스트(모듈이 패키지로 인식될 것, __init__.py 존재)에 의존. 스크립트 직접 실행 시 깨질 수 있으니 주의.

7. __all__와 공개 범위
  from package import * 사용 시, package/__init__.py의 __all__에 명시된 심볼만 노출.
  일반적으로 __all__ 관리 비용이 크므로 import *는 피하고, 명시적 import를 권장.

8. 사이드 이펙트 없는 임포트
  import 시 전역 코드가 실행되므로, 모듈 수준 부수효과(파일 쓰기, 네트워크 등)는 지양.
  상수, 함수/클래스 정의, 가벼운 설정만 모듈 상단에 두고, 무거운 초기화는 if __name__ == "__main__": 또는 함수 내부에서 수행.

9. 타입 힌트/런타임 의존성 주의
  typing.TYPE_CHECKING 가드로 타입 전용 import를 분리하면 순환 참조·런타임 의존성을 줄일 수 있음.
    from typing import TYPE_CHECKING  
      if TYPE_CHECKING:      
        from myapp.models import User
