import os
import pytz
import pandas as pd
import gspread
from gspread.utils import rowcol_to_a1
from datetime import datetime, date
from dotenv import load_dotenv
import logging

from src.news_json import news_json

BASE="https://newsapi.org/v2/"

load_dotenv()
Api_key = os.environ.get('Api_key')



def main():
    try:
        news=news_json(BASE+"top-headlines",{'apiKey':Api_key,'country':'us'})

    except Exception as e:
        logging.error(f"\n 프로그램 실행 중 오류 발생: {e}")
        # 에러 났을 때 에러 메시지를 읽을 수 있도록 창 닫힘 방지
        input("\n[에러] 오류 내용을 확인한 후 엔터를 눌러 종료하세요...")
        
    