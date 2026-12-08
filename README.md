# مكتبة connectedpapers_py للغة APL

مكتبة connectedpapers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `connectedpapers`.

## التثبيت

```
عمار مكتبة تحميل connectedpapers_py
```

أو من داخل مشروعك:

```apl
استورد connectedpapers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `connectedpapers`، فلازم تكون متسطبة:

```
pip install connectedpapers-py
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 19، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونيكتيدبابيرس_جراف_أساس_بابير` | `connectedpapers.graph.BasePaper` | دالة |
| `كونيكتيدبابيرس_جراف_بابير` | `connectedpapers.graph.Paper` | دالة |
| `كونيكتيدبابيرس_جراف_بابير_اوثور` | `connectedpapers.graph.PaperAuthor` | دالة |
| `كونيكتيدبابيرس_جراف_جراف` | `connectedpapers.graph.Graph` | دالة |
| `كونيكتيدبابيرس_جراف_كومون_اوثور` | `connectedpapers.graph.CommonAuthor` | دالة |
| `كونيكتيدبابيرس_جراف_كومون_ريفيرينك` | `connectedpapers.graph.CommonReference` | دالة |
| `كونيكتيدبابيرس_جراف_كومون_سيتاتيون` | `connectedpapers.graph.CommonCitation` | دالة |
| `كونيكتيدبابيرس_جراف_يكستيرنال_I_دس` | `connectedpapers.graph.ExternalIDs` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_جراف_ريسبونس` | `connectedpapers.connected_papers_client.GraphResponse` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_جراف_ريسبونس_ستاتوسيس` | `connectedpapers.connected_papers_client.GraphResponseStatuses` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت` | `connectedpapers.connected_papers_client.ConnectedPapersClient` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_جراف_اسينك` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_graph_async` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_جراف_اسينك_مكرر` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_graph_async_iterator` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_جراف_تزامن` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_graph_sync` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_ريمينينج_وساجيس_اسينك` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_remaining_usages_async` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_ريمينينج_وساجيس_تزامن` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_remaining_usages_sync` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_فري_اكسيس_بابيرس_اسينك` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_free_access_papers_async` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_جلب_فري_اكسيس_بابيرس_تزامن` | `connectedpapers.connected_papers_client.ConnectedPapersClient.get_free_access_papers_sync` | دالة |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_كلينت_نيست_اسينسيو` | `connectedpapers.connected_papers_client.ConnectedPapersClient.nest_asyncio` | دالة |
| `كونيكتيدبابيرس_كونستس_TEST_TOKEN` | `connectedpapers.consts.TEST_TOKEN` | ثابت |
| `كونيكتيدبابيرس_كونستس_اكسيس_TOKEN` | `connectedpapers.consts.ACCESS_TOKEN` | ثابت |
| `كونيكتيدبابيرس_كونستس_كونيكتيد_بابيرس_REST_API` | `connectedpapers.consts.CONNECTED_PAPERS_REST_API` | ثابت |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_SLEEP_TIME_AFTER_ERROR` | `connectedpapers.connected_papers_client.SLEEP_TIME_AFTER_ERROR` | ثابت |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_SLEEP_TIME_بيتوين_تشيكس` | `connectedpapers.connected_papers_client.SLEEP_TIME_BETWEEN_CHECKS` | ثابت |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_اكسيس_TOKEN` | `connectedpapers.connected_papers_client.ACCESS_TOKEN` | ثابت |
| `كونيكتيدبابيرس_كونيكتيد_بابيرس_كلينت_كونيكتيد_بابيرس_REST_API` | `connectedpapers.connected_papers_client.CONNECTED_PAPERS_REST_API` | ثابت |
