import os
import pytz
import pandas as pd
import gspread
from gspread.utils import rowcol_to_a1
from datetime import datetime, date
from dotenv import load_dotenv
import logging
from googletrans import Translator
import asyncio

from api.news_json import news_json
from api.save_data_to_xlsx import save_data_to_xlsx

BASE="https://newsapi.org/v2/"

load_dotenv()
Api_key = os.environ.get('Api_key')



async def main():
    try:
        
        news=news_json(BASE+"top-headlines",{'apiKey':Api_key,'country':'us'})
        
        translator=Translator()
        df_news=pd.DataFrame(news)
        save_data_to_xlsx(df_news,"./금일의 뉴스.xlsx")
        for new in news:
            
            print(f"제목: {new['title']}")
            print(f"출처: {new['source']['name']}")
            translated = await translator.translate(new['description'], dest="ko",src="en")
            print(f"요약: {translated.text}")
            print()

    except Exception as e:
        logging.error(f"\n 프로그램 실행 중 오류 발생: {e}")
        # 에러 났을 때 에러 메시지를 읽을 수 있도록 창 닫힘 방지
        input("\n[에러] 오류 내용을 확인한 후 엔터를 눌러 종료하세요...")
        
if __name__ == "__main__":
    asyncio.run(main())