"""مولّد تلقائياً — مكتبة time_machine لـ APL.

مكتبة time_machine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية time_machine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIME_MACHINE_FUNCS = {
    "وقت_ماتشين_بيتيست_كوليكتيون_موديفيتيمس": "time_machine.pytest_collection_modifyitems",
    "وقت_ماتشين_بيتيست_كونفيجور": "time_machine.pytest_configure",
    "وقت_ماتشين_ترافيل": "time_machine.travel",
    "وقت_ماتشين_ترافيل_إيقاف": "time_machine.travel.stop",
    "وقت_ماتشين_ترافيل_بدء": "time_machine.travel.start",
    "وقت_ماتشين_ترافيلير": "time_machine.Traveller",
    "وقت_ماتشين_ترافيلير_شيفت": "time_machine.Traveller.shift",
    "وقت_ماتشين_ترافيلير_موف_إلى": "time_machine.Traveller.move_to",
    "وقت_ماتشين_ترافيلير_وقت_نس": "time_machine.Traveller.time_ns",
    "وقت_ماتشين_نيف_نمط": "time_machine.NaiveMode",
    "وقت_ماتشين_وقت_ماتشين_فيكستور": "time_machine.TimeMachineFixture",
    "وقت_ماتشين_وقت_ماتشين_فيكستور_إيقاف": "time_machine.TimeMachineFixture.stop",
    "وقت_ماتشين_وقت_ماتشين_فيكستور_شيفت": "time_machine.TimeMachineFixture.shift",
    "وقت_ماتشين_وقت_ماتشين_فيكستور_موف_إلى": "time_machine.TimeMachineFixture.move_to",
    "وقت_ماتشين_يكستراكت_تيميستامب_تزنام": "time_machine.extract_timestamp_tzname",
}

TIME_MACHINE_CONSTS = {
    "وقت_ماتشين_HAVE_TZSET": "time_machine.HAVE_TZSET",
    "وقت_ماتشين_HAVE_بيتيست": "time_machine.HAVE_PYTEST",
    "وقت_ماتشين_HAVE_داتيوتيل": "time_machine.HAVE_DATEUTIL",
    "وقت_ماتشين_سيستيم_EPOCH_تيميستامب_NS": "time_machine.SYSTEM_EPOCH_TIMESTAMP_NS",
    "وقت_ماتشين_نانوسيكوندس_PER_ثانية": "time_machine.NANOSECONDS_PER_SECOND",
}

IMPORT_MODULES = ['time_machine']
IMPORT_CHECK = r"(?<![\w.])(?:time_machine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIME_MACHINE_HELP = [
    "# time_machine - مكتبة time_machine للغة APL",
]

_TIME_MACHINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _time_machine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIME_MACHINE_CONSTS:
        return TIME_MACHINE_CONSTS[word]
    if word in TIME_MACHINE_FUNCS:
        return TIME_MACHINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIME_MACHINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIME_MACHINE_TOKEN.sub(_time_machine_replace, text)
