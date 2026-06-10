import os
import pandas as pd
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
        backup_dir = os.path.join('.', 'Backups')
        os.makedirs(backup_dir, exist_ok=True)

        try:
            news = pd.read_excel(os.path.join(backup_dir, f'금일의 뉴스_{datetime.today().strftime("%Y-%m-%d")}.xlsx'))
            df_news = pd.DataFrame(news)
            print(f'{datetime.today().strftime("%m월%d일")} 자 뉴스를 열람 합니다.')    

                
        except Exception as e:
            print(f'{datetime.today().strftime("%m월%d일")} 자 뉴스를 로딩 합니다.')
            news=news_json(BASE+"top-headlines",{'apiKey':Api_key,'country':'us'})
            df_news=pd.DataFrame(news)
            name = []
            for source in df_news['source']:
                name.append(source['name'])
            df_news['source'] = name
            save_data_to_xlsx(df_news,os.path.join(backup_dir, f'금일의 뉴스_{datetime.today().strftime("%Y-%m-%d")}.xlsx'))

        translator=Translator()
        for index, news in df_news.iterrows():
            print(f"{index}. {news['title']}")
            print(f"출처: {news['source']}{f' - {news['author']}' if pd.notna(news['author']) else ''}")
            # 비동기 함수(async def) 내부에서 실행되어야 함
            translated = await translator.translate(news['description'], dest="ko", src="en")
            print(f"요약: {translated.text}")
            print(f"***\n{news['content']}\n***")
        
    except Exception as e:
        logging.error(f"\n 프로그램 실행 중 오류 발생: {e}")
        # 에러 났을 때 에러 메시지를 읽을 수 있도록 창 닫힘 방지
        input("\n[에러] 오류 내용을 확인한 후 엔터를 눌러 종료하세요...")
        
if __name__ == "__main__":
    asyncio.run(main())