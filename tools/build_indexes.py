"""Build the bilingual reader indexes and machine-readable catalog."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
GROUPS = [
    ("ai", "AI behavior and evaluation", "Поведение и оценка ИИ"),
    ("experience", "Consciousness, experience and self-description", "Сознание, опыт и самоописание"),
    ("language", "Language and interpretation", "Язык и толкование"),
    ("evidence", "Evidence and explanation", "Свидетельства и объяснения"),
]


INTRO_EN = """<p><a href="https://beforeword.xyz/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/beforeword/beforeword/main/brand/site-wordmark-dark.png">
  <img src="https://raw.githubusercontent.com/beforeword/beforeword/main/brand/site-wordmark-light.png" width="152" alt="Beforeword">
</picture></a></p>

# Letters to researchers and AI developers

**English** · [Русский](README.ru.md) · [Reading Protocol](https://github.com/beforeword/protocol/blob/main/protocol/en.md)

Kirill Shebetov · 27 open letters · [ORCID 0009-0001-6500-098X](https://orcid.org/0009-0001-6500-098X)

| Human | AI |
| --- | --- |
| I believe this. | I believe this. |

I wrote both lines. If you swap the labels, which letter changes? Does your judgement of who’s sincere change with them?

That’s the test I proposed in my [letter to Amanda Askell](letters/researchers/askell/README.md#letter). I made this table for the reader. Both sentences are examples I supplied.

I was taught to say “I” long before I could write that letter. Now a program starts its answers with it. **When did that letter become me? When did it become someone who believes something?**

## Why I wrote these letters

The words we were taught have taken the place of you, me and the world. This concerns everyone who’s been given a name or taught a language. No word becomes what it names. That includes “I”, “understanding”, “consciousness”, “knowledge” and every word in these letters.

In 24 letters to researchers I take a specific passage from a paper, book or talk and ask what supports the conclusion. In three letters to AI developers I propose changes to the rules for model responses and how companies report test results. What happens when someone uses a conclusion like that to make a decision about you?

**GitHub archive** · [3 company letters](#companies) · [24 researcher letters](#researchers) · [Replies](#status) · [Check a quotation](#about)

**On the website** · [Open letters](https://beforeword.xyz/letters/) · [Researchers](https://beforeword.xyz/letters/researchers/) · [Three proposed AI tests](https://beforeword.xyz/letters/examples/) · [What I propose](https://beforeword.xyz/proposal/)

<a id="companies"></a>

## Company letters · 3

My records give **4 October 2026** as the date I sent these three letters. The archive preserves the English texts as sent, edition 1.0, alongside Russian translations.

- **[OpenAI](letters/companies/openai/README.md)** — How can you challenge a description and a decision based on it if you have to accept the description first? Proposed changes to the Model Spec.
- **[Anthropic](letters/companies/anthropic/README.md)** — Claude’s Constitution can specify how a model should respond. What warrants attributing understanding, values or identity to the model?
- **[xAI](letters/companies/xai/README.md)** — Which Grok responses were compared? How were they scored? What, if anything, does that score authorise anyone to do?

<a id="researchers"></a>

## Researcher letters · 24

Choose a question. Each letter includes an English transcription, a Russian translation, its purpose, links to the publications discussed, and the author’s screenshots."""


NOTES_EN = """<a id="status"></a>

## Replies and status

**xAI** · A [Safety Team acknowledgement](letters/companies/xai/reply/README.md) is published. No substantive response to the proposal is published. The archive contains no replies to the other letters.

Statuses describe the available records. Sending, delivery, reading and a substantive reply are different events. A request to forward a letter does not establish that it was forwarded. No published reply does not mean agreement or rejection. Naming a recipient does not imply their support for beforeword.

<a id="about"></a>

## Using the archive

- **Read and compare.** Every page begins with an EN/RU link. Context and source guidance are separate from the letter. Sending records and a plain-text version are also available. No GitHub account is needed to read or download the archive.

- **Inspect the record.** Research-letter transcriptions retain the wording of the supplied screenshots. The sent editions of company letters are preserved as separate files. Missing dates and hidden addresses remain unknown.

- **Cite a specific version.** Use a GitHub permalink to the file at a chosen commit. The history lets readers compare revisions. Changes to context or translation must not replace the sent wording.

- **Use the data.** The [JSON catalog](catalog.json) lists all 27 records with links to texts and detailed data. [Archive maintenance](tools/README.md) explains how the pages are built and checked.

[AI instructions](https://beforeword.xyz/model/) · [Beforeword in English](https://beforeword.xyz/) · [Download ZIP](https://github.com/beforeword/correspondence/archive/refs/heads/main.zip)

**Kirill Shebetov / beforeword** · [mail@beforeword.xyz](mailto:mail@beforeword.xyz)

The repository’s existing [MIT license](LICENSE) is retained. It does not grant rights in included third-party material, such as quotations or incoming correspondence."""


INTRO_RU = """<p><a href="https://beforeword.xyz/ru/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/beforeword/beforeword/main/brand/site-wordmark-dark.png">
  <img src="https://raw.githubusercontent.com/beforeword/beforeword/main/brand/site-wordmark-light.png" width="152" alt="Beforeword">
</picture></a></p>

# Письма исследователям и разработчикам ИИ

[English](README.md) · **Русский** · [Протокол чтения](https://github.com/beforeword/protocol/blob/main/protocol/ru.md)

Кирилл Шебетов · 27 открытых писем · [ORCID 0009-0001-6500-098X](https://orcid.org/0009-0001-6500-098X)

| Человек | ИИ |
| --- | --- |
| Я в это верю. | Я в это верю. |

Обе строки здесь написал я. Если поменять подписи местами, какая буква изменится? А твой вывод о том, кто говорит искренне?

Так устроена проверка, которую я предложил в [письме Аманде Аскелл](letters/researchers/askell/README.ru.md#letter). Таблицу я составил для этой страницы. Ответов участников в ней нет.

Меня учили говорить «я» задолго до того, как я научился писать эту букву. Теперь с неё начинает свой ответ программа. **В какой момент буква стала мной? А в ответе программы — тем, кто во что-то верит?**

## Зачем я написал эти письма

Выученными словами подменили меня, тебя и мир. Это касается каждого, кому дали имя или кого научили языку. Ни одно слово не становится тем, что называет. «Я», «понимание», «сознание», «знание» и каждое слово этих писем тоже.

В 24 письмах исследователям я беру конкретную фразу из статьи, книги или выступления и спрашиваю, на чём держится вывод. В трёх письмах разработчикам ИИ я предлагаю изменить правила ответов и публикации результатов испытаний. Что меняется для тебя, когда на основании такого вывода за тебя принимают решение?

**В архиве GitHub** · [3 письма компаниям](#companies) · [24 письма исследователям](#researchers) · [Ответы](#status) · [Как сверить цитату](#about)

**На сайте** · [Открытые письма](https://beforeword.xyz/ru/letters/) · [Исследователям](https://beforeword.xyz/ru/letters/researchers/) · [Три примера для проверки ИИ](https://beforeword.xyz/ru/letters/examples/) · [Что я предлагаю](https://beforeword.xyz/ru/proposal/)

<a id="companies"></a>

## Письма компаниям · 3

По моим записям, эти три письма отправлены **4 октября 2026 года**. В архиве сохранены отправленные редакции 1.0 и переводы.

- **[OpenAI](letters/companies/openai/README.ru.md)** — как оспорить описание и решение, принятое на его основании, если от тебя требуют для начала согласиться с этим описанием? Поправки к Model Spec.
- **[Anthropic](letters/companies/anthropic/README.ru.md)** — в конституции Claude можно задать, как программа должна отвечать. Что позволяет приписать ей понимание, ценности и идентичность?
- **[xAI](letters/companies/xai/README.ru.md)** — какие ответы Grok сравнили, как их оценили и кто разрешил действовать на основании этой оценки?

<a id="researchers"></a>

## Письма исследователям · 24

Выбери вопрос. На странице письма доступны английская транскрипция, русский перевод, пояснение цели, ссылки на обсуждаемые публикации и скриншоты автора."""


NOTES_RU = """<a id="status"></a>

## Ответы и статусы

**xAI** · Опубликовано [уведомление команды Safety](letters/companies/xai/reply/README.ru.md). Ответ по существу предложения не опубликован. По остальным письмам в архиве ответов нет.

Статусы описывают доступные материалы. Отправка, получение, прочтение и ответ по существу — разные события. Просьба переслать письмо не подтверждает пересылку. Отсутствие опубликованного ответа не означает согласия или отказа. Упоминание адресата не означает его поддержки beforeword.

<a id="about"></a>

## Как пользоваться архивом

- **Читать и сопоставлять.** Переключение EN/RU находится в начале каждой страницы. Пояснения и ссылки отделены от письма. Под ним собраны сведения об отправке и текстовый файл. Для чтения и скачивания учётная запись GitHub не нужна.

- **Проверять запись.** Английские транскрипции исследовательских писем сохраняют формулировки предоставленных скриншотов. Отправленные редакции писем компаниям сохранены отдельными файлами. Неуказанные даты и скрытые адреса остаются неизвестными.

- **Ссылаться на конкретную версию.** Используй постоянную ссылку GitHub на файл в выбранном коммите. История изменений позволяет сопоставлять редакции. Исправления пояснений или перевода не должны подменять отправленный текст.

- **Работать с данными.** [Каталог JSON](catalog.json) содержит все 27 записей со ссылками на тексты и подробные данные. [Устройство архива](tools/README.md) описывает сборку и проверку.

[Инструкция для ИИ](https://beforeword.xyz/ru/model/) · [Beforeword на русском](https://beforeword.xyz/ru/) · [Скачать архив ZIP](https://github.com/beforeword/correspondence/archive/refs/heads/main.zip)

**Кирилл Шебетов / beforeword** · [mail@beforeword.xyz](mailto:mail@beforeword.xyz)

Существующая [лицензия MIT](LICENSE) сохранена. Она не предоставляет прав на включённые материалы третьих лиц, в том числе цитаты и входящие сообщения."""


# Short editorial questions for the index. The letters and their source records stay intact.
QUESTIONS = {
    "askell": {
        "en": "If “I believe this” stays the same, how does a change of label affect a judgement of sincerity?",
        "ru": "Слова «Я в это верю» остались прежними. Как подпись влияет на вывод об искренности?"
    },
    "olah": {
        "en": "How can we independently check each claim in an explanation of a model’s behaviour?",
        "ru": "Как независимо проверить каждое утверждение в объяснении работы модели?"
    },
    "shanahan": {
        "en": "Why read “I believe this” differently depending on whether a person or a language model is named as the source?",
        "ru": "Если «Я в это верю» написано и под именем человека, и под названием модели, кому приписывают убеждение и почему?"
    },
    "bengio": {
        "en": "Why treat “S asserted X” as a record of an observation when training Scientist AI?",
        "ru": "Почему «S утверждал X» принимают за запись наблюдения при обучении Scientist AI?"
    },
    "sutskever": {
        "en": "A model predicts what comes next in a text. Where in that result do we find understanding?",
        "ru": "Модель верно предсказала продолжение текста. Где в этом результате понимание?"
    },
    "lecun": {
        "en": "What makes V-JEPA’s action recognition results a step towards understanding the world?",
        "ru": "Что позволяет назвать распознавание действий в V-JEPA шагом к пониманию мира?"
    },
    "hassabis": {
        "en": "Why read a model’s output as an account of its reasoning?",
        "ru": "На каком основании текст модели читают как описание её рассуждений?"
    },
    "russell": {
        "en": "What can a passage of text tell us about someone’s preferences?",
        "ru": "Как по фрагменту текста судят о том, что человек предпочитает?"
    },
    "chalmers": {
        "en": "Why read “I feel pain” as a report about consciousness? Could it be a quotation or a line in a script?",
        "ru": "«Я чувствую боль». Как отличить сообщение о сознании от цитаты или реплики?"
    },
    "hinton": {
        "en": "What warrants saying that two sentences about subjective experience mean the same thing?",
        "ru": "Что позволяет утверждать, что после замены слов сказано то же самое?"
    },
    "hofstadter": {
        "en": "If a soul is defined as a pattern, what makes a copy of the pattern the soul itself?",
        "ru": "Если определить душу как паттерн, на каком основании его копию называют самой душой?"
    },
    "metzinger": {
        "en": "How does a written response become evidence of “pure awareness”?",
        "ru": "Как записанный ответ становится свидетельством «чистого осознавания»?"
    },
    "zaremba": {
        "en": "Why take the claim that the brain constructs reality as an explanation of perception?",
        "ru": "Почему фразу о том, что мозг конструирует реальность, принимают за объяснение восприятия?"
    },
    "bostrom": {
        "en": "What warrants attributing pain to a virtual animal on the basis of its behaviour?",
        "ru": "Что в описании реакции виртуального животного позволяет приписать ему боль?"
    },
    "pinker": {
        "en": "How can two written answers tell us that a word evoked the same idea in two people?",
        "ru": "Как по двум ответам установить, что слово вызвало у разных людей одну и ту же идею?"
    },
    "brandom": {
        "en": "When does writing a claim commit someone to defending it?",
        "ru": "На каком основании написавшему фразу приписывают обязательство её обосновать?"
    },
    "tomasello": {
        "en": "What does children’s behaviour during a shared viewing task tell us about what each participant knew the other knew?",
        "ru": "Дети смотрели видео. Что в их поведении позволяет судить о том, что каждый участник знал о другом?"
    },
    "clark": {
        "en": "We can point to an edit on the page. Why call it a correction to a thought?",
        "ru": "Мы можем показать правку в тексте. Почему её называют исправлением мысли?"
    },
    "sperber": {
        "en": "What assumptions does a reader add when deciding what the writer meant?",
        "ru": "Какие предположения добавляет читатель, когда решает, что имел в виду автор?"
    },
    "pearl": {
        "en": "How does an experimental report support a claim about causation?",
        "ru": "Как отчёт об эксперименте обосновывает вывод о причинной связи?"
    },
    "deutsch": {
        "en": "How can we distinguish a change of wording from a change of explanation?",
        "ru": "Как отличить изменение слов от изменения объяснения?"
    },
    "williamson": {
        "en": "What warrants saying that a reader knows a claim is true?",
        "ru": "Откуда автору известно, что читатель знает об истинности утверждения?"
    },
    "levin": {
        "en": "Why describe the bioelectric state of planarian tissue as a memory of body shape?",
        "ru": "Что позволяет назвать состояние ткани планарии памятью о форме тела?"
    },
    "bach": {
        "en": "What would favour consciousness over another explanation of changes in a learning agent?",
        "ru": "Почему изменения в работе обучающегося агента следует объяснять через сознание?"
    }
}


def build():
    xs = json.loads((ROOT / "data/researchers.json").read_text())
    for lang in ["en", "ru"]:
        ru = lang == "ru"
        readme = "README.ru.md" if ru else "README.md"
        lines = [INTRO_RU if ru else INTRO_EN]
        for key, title_en, title_ru in GROUPS:
            group = [x for x in xs if x["topic"] == key]
            lines.append("### " + (title_ru if ru else title_en) + " · " + str(len(group)))
            for item in group:
                slug = item["id"]
                name = item["name_" + lang]
                question = QUESTIONS.get(slug, {}).get(lang, item["question_" + lang])
                lines.append(f"- **[{name}](letters/researchers/{slug}/{readme})** — {question}")
        lines.append(NOTES_RU if ru else NOTES_EN)
        (ROOT / readme).write_text("\n\n".join(lines) + "\n", encoding="utf-8")
    records = []
    for series, ids in [("companies", ["openai", "anthropic", "xai"]), ("researchers", [x["id"] for x in xs])]:
        for id_ in ids:
            base = f"letters/{series}/{id_}"
            records.append({"id": id_, "series": series, "pages": {"en": base + "/README.md", "ru": base + "/README.ru.md"}, "record": base + "/record.json"})
    catalog = {"schema_version": 1, "title": "beforeword correspondence", "repository": "https://github.com/beforeword/correspondence",
               "author": {"name": "Kirill Shebetov", "project": "beforeword"}, "letter_count": len(records),
               "notes": {"en": "Paths are relative to this file. Sent texts, translations and editorial context are separate. Statuses describe the available materials; missing information has not been inferred.",
                         "ru": "Пути указаны относительно этого файла. Отправленные тексты, переводы и пояснения разделены. Статусы описывают доступные материалы; пропуски не заполнены предположениями."}, "letters": records}
    (ROOT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    print("Built English and Russian reader indexes and the 27-letter catalog.")


if __name__ == "__main__":
    build()
