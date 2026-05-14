import pandas as pd
import logging 

def save_data_to_xlsx(data_list: pd.DataFrame | list, file_name: str) -> bool:
    """
    데이터(DataFrame 또는 List)를 엑셀 파일로 저장하는 함수
    """
    # 1. 입력 데이터 타입 확인 및 DataFrame으로 통일
    if isinstance(data_list, list):
        df = pd.DataFrame(data_list)
    elif isinstance(data_list, pd.DataFrame):
        df = data_list
    else:
        # 리스트나 데이터프레임이 아닌 경우 즉시 종료
        logging.error(f"에러: {type(data_list).__name__} 타입은 변환이 불가능합니다. (리스트나 데이터프레임을 입력해주세요.)")
        return False

    # 2. 데이터 엑셀 저장 및 예외 처리 (통합)
    try:
        df.to_excel(file_name, index=False, engine='openpyxl')
        logging.info(f"성공: [{file_name}] 파일이 생성되었습니다.")
        return True
        
    except PermissionError:
        logging.error(f"에러: 파일 쓰기 권한이 없습니다. 엑셀 파일([{file_name}])이 열려 있다면 닫고 다시 시도해 주세요.")
        return False
            
    except ModuleNotFoundError:
        logging.error("에러: 'openpyxl' 모듈이 설치되어 있지 않습니다. 터미널에서 'pip install openpyxl'을 실행해 주세요.")
        return False
            
    except Exception as e:
        logging.error(f"예기치 못한 에러가 발생했습니다: {e}")
        return False