# دفتر منابع

شماره‌ها مطابق فهرست مطالعاتی ۱۷ دسامبر ۲۰۲۶ هستند. از هر صفحه بخش مشخص‌شده بررسی شده است. نام پیوند و عنوان بخش، محل مراجعه‌اند. ستون روش بازنویسی کاربردی است. ستون آخر احتیاط‌های این بسته است و لزوماً گفتهٔ ناشر نیست. تاریخ‌ها، تک‌تک مثال‌ها، خروجی سرویس‌های تعاملی و نتایج تجربی ناشران مستقلاً راستی‌آزمایی نشده‌اند. شمارهٔ PDF از جلد به‌عنوان صفحهٔ اول حساب شده است.


## مبانی

| ردیف و منبع | بخش | روش و محل استفاده | محدودیت در کاربرد |
|---|---|---|---|
| 1. [Google · Introduction to LLMs](https://developers.google.com/machine-learning/crash-course/llm) | Context و N-gram | در متن طولانی، شواهد لازم را در پنجرهٔ زمینه نگه دار. | شمار واژه برآورد دقیقی از تعداد توکن نیست. |
| 2. [AWS · What is prompt engineering?](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-prompt-engineering.html) | What is prompt engineering? / Entity extraction | برای استخراج، نوع موجودیت و متن ورودی را تعیین کن. | استخراج به‌تنهایی چیزی دربارهٔ درستی منبع نمی‌گوید. |
| 3. [OpenAI · ChatGPT prompting basics](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt) | Iterative refinement و Requesting a different tone | اگر لحن نامناسب بود، مخاطب و لحن مطلوب را مشخص و دوباره مقایسه کن. | تغییر لحن خطای محتوایی را رفع نمی‌کند. |
| 4. [OpenAI · Creating a good prompt](https://help.openai.com/en/articles/4936848-how-do-i-create-a-good-prompt-for-an-ai-model) | مقدمه، مثال واگذاری کار | درخواست را چنان بنویس که همکار تازه‌وارد با اطلاعات موجود بتواند شروع کند. | جزئیات بی‌اثر را حذف کن. |
| 5. [Google Cloud · Introduction to prompting](https://docs.cloud.google.com/gemini/platform/models/prompts/introduction-prompt-design) | Task و Contextual information | در کار مبتنی بر سند، وظیفه و داده را جدا کن. | صرف افزودن سند، روش استفاده از آن را مشخص نمی‌کند. |
| 6. [GitHub · Agent terminology](https://github.blog/ai-and-ml/decoding-the-new-ai-lingo-loops-harnesses-squads-hill-climbing-oh-my/) | Loop engineering و Harnesses | برای کار تکراری، بازخورد هر دور و شرط پایان را تعیین کن. | اجرای آزمون به ابزار میزبان وابسته است. |

## طراحی

| ردیف و منبع | بخش | روش و محل استفاده | محدودیت در کاربرد |
|---|---|---|---|
| 7. [OpenAI · ChatGPT Enterprise prompting guide](https://developers.openai.com/cookbook/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide) | §2 Mindset | در تحویل حرفه‌ای، مخاطب، قالب و معیار تصمیم را بنویس. | معیار سازمانی ناگفته را بدیهی فرض نکن. |
| 8. [Google Cloud · Ten developer prompts](https://cloud.google.com/blog/topics/developers-practitioners/10-indispensable-prompts-our-team-refuses-to-build-without?hl=en) | Build a spec | برای قابلیت چندبخشی، ابتدا مشخصات قابل بازبینی بخواه. | جزئیات فناوری نمونه را بدون تطبیق به پروژه منتقل نکن. |
| 9. [Google · Gemini prompt design](https://ai.google.dev/gemini-api/docs/prompting-strategies) | Zero-shot vs few-shot prompts | برای قالب ظریف الگوی ورودی و خروجی بده و تعداد مثال‌ها را بیازما. | مثال‌های هم‌شکل می‌توانند تنوع را محدود کنند. |
| 10. [Anthropic · Claude prompting practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Structure prompts with XML tags و Long context prompting | در چند سند، برچسب‌های جدا برای سند، مثال و پرسش بگذار و پرسش را پس از متن بلند بیاور. | برچسب مرز امنیتی نیست. |
| 11. [Microsoft · Prompt engineering techniques](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering) | Prompt components / Instructions | برای عیب‌یابی، دستور را از محتوای اصلی جدا بررسی کن. | همهٔ مؤلفه‌ها برای هر درخواست لازم نیستند. |
| 12. [AWS · Prompt engineering concepts](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-engineering-guidelines.html) | Components of a prompt | بخش‌های دستور، زمینه، ورودی و قالب پاسخ را متناسب با وظیفه انتخاب کن. | سازگاری قالب را روی مدل مقصد بسنج. |
| 13. [Google Cloud · Prompting strategies](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies) | Prompt engineering workflow | قبل از بازنویسی، خروجی مطلوب و مورد آزمون را تعیین کن. | موفقیت یک نمونه نشانهٔ پایداری نیست. |
| 14. [OpenAI · API prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) | Message roles and instruction following | در API، قواعد پایدار را در نقش پشتیبانی‌شدهٔ بالاتر و ورودی متغیر را در پیام کاربر بگذار. | نقش ساختگی در چت همان اثر را ندارد. |
| 15. [OpenAI · API best practices](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api) | §§۴ تا ۷ | برای کار ساده بدون مثال شروع کن. | اگر فرم خروجی می‌لغزد نمونه بده و به‌جای منع مبهم، رفتار جایگزین تعیین کن. نمونه تضمین قالب نیست. |
| 16. [OpenAI · Prompt generation](https://developers.openai.com/api/docs/guides/prompt-generation) | Prompts / Meta-prompts | برای اصلاح پرامپت قبلی، قیود اصلی را نگه دار و خروجی را صریح کن. | متن تولیدشده را پیش از استفاده با نیاز اولیه بسنج. |
| 17. [OpenAI · Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | Structured Outputs vs JSON mode | برای مصرف ماشینی در مدل پشتیبان، طرح‌واره بخواه. | JSON معتبر الزاماً مطابق طرح‌واره نیست و تطابق هم صحت مقدار را تضمین نمی‌کند. |

## زمینه و بازیابی

| ردیف و منبع | بخش | روش و محل استفاده | محدودیت در کاربرد |
|---|---|---|---|
| 18. [GitHub · Context engineering](https://github.blog/ai-and-ml/generative-ai/want-better-ai-outputs-try-context-engineering/) | §§1–2 Custom instructions / Reusable prompts | قواعد مشترک مخزن را از الگوی کار تکراری جدا کن. | جزئیات یک درخواست را دائمی نکن. |
| 19. [Anthropic · Context engineering for agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Why context engineering is important | برای کار طولانی شواهد با ارزش بالا را نگه دار. | انباشت زمینهٔ کم‌ربط می‌تواند بازیابی جزئیات را تضعیف کند. |
| 20. [Microsoft · RAG prompt engineering](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-prompt-engineering) | Structure a RAG prompt / System message | در پاسخ سندمحور، حدود استناد و رفتار هنگام نبود شواهد را تعیین کن. | پرامپت جای سند بازیابی‌نشده را پر نمی‌کند. |
| 21. [Anthropic · Agent memory](https://www.anthropic.com/research/components-of-agent-memory) | Memory notes | برای استفادهٔ بعدی، یادداشت را با توجه به نیاز آینده انتخاب کن. | پیش‌بینی نیاز آینده ناقص است و یادداشت ممکن است کهنه شود. |
| 22. [Google Cloud · Beyond static prompts](https://cloud.google.com/blog/topics/developers-practitioners/beyond-static-prompts-with-google-adk) | Centralized Metadata Registry | وقتی چند پیکربندی داری، تنظیمات مرتبط با همان کار را هنگام اجرا انتخاب کن. | این کار به زیرساخت تنظیمات معتبر نیاز دارد. |

## ارزیابی و مهاجرت

| ردیف و منبع | بخش | روش و محل استفاده | محدودیت در کاربرد |
|---|---|---|---|
| 23. [OpenAI · Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | Design your eval process | هدف، مجموعهٔ داده و معیار را پیش از مقایسه تثبیت کن. | سنجهٔ خودکار را با قضاوت انسانی تطبیق بده. |
| 24. [Anthropic · Agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | The structure of an evaluation | در کار ابزارمحور هم رد اقدامات و هم وضعیت نهایی را بسنج. | ادعای موفقیت در پیام کافی نیست. |
| 25. [Anthropic · Infrastructure noise](https://www.anthropic.com/research/infrastructure-noise) | How this affects measurement | در آزمون کدنویسی منابع اجرا را یکسان کن و خطای زیرساخت را جدا بشمار. | اختلاف اندک ممکن است از محیط باشد. |
| 26. [Anthropic · Evaluation awareness](https://www.anthropic.com/research/eval-awareness-browsecomp) | Typical contamination and eval awareness | در آزمون وب، مسیر رسیدن به جواب را برای دسترسی به پاسخ‌نامه بررسی کن. | امتیاز آلوده نمایندهٔ توان مستقل نیست. |
| 27. [AWS · Migrating and optimizing prompts](https://aws.amazon.com/blogs/machine-learning/migrate-your-prompts-to-new-models-and-optimize-them-on-amazon-bedrock/) | Console، گام‌های ۳ و ۵ | برای مهاجرت مدل، دادهٔ نمونهٔ مشترک بساز و خروجی‌های بهینه‌سازی را مقایسه کن. | نتیجه به نمایندگی داده‌ها وابسته است. |
| 28. [Anthropic · Safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) | Safety first / Run evals safely | برای ارزیابی حساس، محیط کنترل‌شده و بازبین متخصص تعیین کن. | آزمون را به اقدام واقعی پرخطر وصل نکن. |

## مدیریت و محصول

| ردیف و منبع | بخش | روش و محل استفاده | محدودیت در کاربرد |
|---|---|---|---|
| 29. [OpenAI · ChatGPT for managers](https://academy.openai.com/public/clubs/work-users-ynjqu/resources/use-cases-for-managers) | Strategic planning & alignment / Plan a hiring roadmap | با دادهٔ رشد و ساختار تیم، زمان و دلیل جذب هر نقش را بخواه. | پیشنهاد استخدام مصوبه نیست. |
| 30. [OpenAI · ChatGPT for product](https://academy.openai.com/public/clubs/work-users-ynjqu/resources/use-cases-product) | Competitive & market research / Compare competitors’ onboarding UX | مراحل و اصطکاک ورود رقبا را در جدول مقایسه کن. | بدون دسترسی مستقیم، تصویر یا مشاهده نساز. |
| 31. [Google · Executives and leadership](https://workspace.google.com/intl/en/resources/ai/prompts-for-executives/) | مثال CIO، گزارش فنی برای CEO | برای مدیرعامل یافته‌های فنی را به پیامد تصمیم وصل کن. | خلاصه را در حدود گزارش نگه دار. |
| 32. [Google · Frontline management](https://workspace.google.com/resources/ai/prompts-for-frontline-management/) | مثال warehouse inventory audit | برای اختلاف موجودی، فرمول مقایسهٔ شمارش و ثبت را بخواه و ردیف‌های متفاوت را بازبینی کن. | اختلاف علت را ثابت نمی‌کند. |
| 33. [Google · Startup leaders](https://workspace.google.com/intl/en_in/resources/ai/prompts-for-startups/) | مثال user feedback survey spreadsheet | برای پاک‌سازی بازخورد قواعد خالی‌ها را به تفکیک ستون بده و نسخهٔ جدید بخواه. | حذف سطر فقط با معیار مشخص مجاز است. |
| 34. [OpenAI · Government leadership prompts](https://academy.openai.com/en/public/resources/govt-prompt-pack-for-leaders) | How to use the pack / Executive Decision Support | برای یادداشت تصمیم، اسناد مرتبط، سطح مخاطب و طول را مشخص کن. | پیش از انتشار، مسئول انسانی صحت و تناسب را بسنجد. |
| 35. [OpenAI · Agency director prompt pack](https://academy.openai.com/public/clubs/government/blogs/chatgpt-state-state-agency-secretary-or-director-prompt-pack) | PDF، صفحهٔ ۷، Division handoff checklist | برای تحویل مسئولیت، هر مورد بررسی را به برنامه یا صورت‌جلسه وصل کن. | نیاز به بررسی را خطای قطعی معرفی نکن. |
| 36. [OpenAI · HR director prompt pack](https://academy.openai.com/public/clubs/government/blogs/chatgpt-local-local-human-resources-director-prompt-pack) | PDF، صفحهٔ ۵، Orientation agenda | برای معارفه از چک‌لیست مصوب، ترتیب، آمادگی و پیگیری بساز. | زمان و مسئول پیشنهادی را برچسب بزن. |

## مهندسی

| ردیف و منبع | بخش | روش و محل استفاده | محدودیت در کاربرد |
|---|---|---|---|
| 37. [OpenAI · ChatGPT for engineers](https://academy.openai.com/en/public/clubs/work-users-ynjqu/resources/use-cases-engineers) | Technical reviews & documentation | برای بازبینی فنی، تغییر و زمینه را بده و نکات قابل پیگیری بخواه. | بررسی متن اثبات اجرای تست نیست. |
| 38. [OpenAI · Engineering with Codex](https://openai.com/business/learn/how-openai-uses-codex/) | Use case 4 / Improving test coverage | برای افزایش پوشش، محدودهٔ مشخص و مسیرهای فاقد آزمون را هدف بگیر. | افزایش پوشش به‌تنهایی کیفیت را ثابت نمی‌کند. |
| 39. [Anthropic · Building a C compiler](https://www.anthropic.com/research/building-c-compiler) | Running Claude in parallel | برای کار مستقل، تقسیم مسئولیت و آزمون ادغام تعریف کن. | وابستگی مشترک می‌تواند عامل‌ها را روی یک مشکل متمرکز کند. |
| 40. [OpenAI · Harness engineering](https://openai.com/index/harness-engineering/) | Enforcing architecture and taste | قاعدهٔ معماری تکرارشونده را به بررسی خودکار با پیام اصلاح تبدیل کن. | قضاوت کیفی همچنان بازبینی می‌خواهد. |
| 41. [Anthropic · Long-running applications](https://www.anthropic.com/research/harness-design-long-running-apps) | Running the harness / Removing the sprint construct | برای پروژهٔ بلند، ساخت و ارزیابی را جدا کن. | با تغییر توان مدل، نیاز به تقسیم ثابت مراحل را دوباره بسنج. |
| 42. [GitHub · Agent-driven development](https://github.blog/ai-and-ml/github-copilot/agent-driven-development-in-copilot-applied-science/) | Prompting strategies، مثال regression tests | برای جلوگیری از تغییر معیار قبولی، آزمون مرجع را تحت بازبینی انسانی نگه دار. | متن پرامپت به‌تنهایی دسترسی نوشتن را نمی‌بندد. |
| 43. [Anthropic · Scaling managed agents](https://www.anthropic.com/research/managed-agents) | Decouple the brain from the hands | در طراحی عامل، قرارداد میان تصمیم‌گیری و ابزار اجرا را روشن کن. | قابلیت اجرا را از محیط واقعی بگیر. |
| 44. [OpenAI · Enterprise Codex rollout](https://openai.com/index/scaling-codex-to-enterprises-worldwide/) | بند نمونه‌های Virgin Atlantic و Ramp | برای انتخاب کاربرد سازمانی، یک جریان مشخص مثل بازبینی کد را هدف بگیر. | تجربهٔ یک سازمان پیش‌بینی بازده دیگری نیست. |
| 45. [AWS · AI customization spectrum](https://aws.amazon.com/blogs/machine-learning/the-generative-ai-customization-spectrum-from-prompt-engineering-to-custom-models-on-aws/) | Decision flow و Technical breakdown | اگر مسئله دسترسی به دانش است، بازیابی را ارزیابی کن. | برای تغییر رفتار پایدار، پس از سنجش روش ساده‌تر به سفارشی‌سازی فکر کن. هزینه و داده تعیین‌کننده‌اند. |
