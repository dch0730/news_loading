from src.load_response import load_response 




def news_json(url:str,parameters:dict):
    # 1. XML 문자열 파싱 (바이트 그대로 전달해도 파싱됩니다)
    

    response= load_response(url,parameters).json()
   
    if not response:
            raise ValueError(f"뉴스 기사 로딩에 실패하였습니다.")

    news = response["articles"]


    
    

    return(news) 
    


