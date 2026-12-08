"""مولّد تلقائياً — مكتبة bitbot_primitives لـ APL.

مكتبة agentkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITBOT_PRIMITIVES_FUNCS = {
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير": "agentkit.outcomes.OutcomeTracker",
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير_إحصاءات": "agentkit.outcomes.OutcomeTracker.stats",
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير_إحصاءات_حسب_شرط": "agentkit.outcomes.OutcomeTracker.stats_by_condition",
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير_جلب_بيندينج": "agentkit.outcomes.OutcomeTracker.get_pending",
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير_جلب_ريسينت": "agentkit.outcomes.OutcomeTracker.get_recent",
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير_ريكورد_اوتكوم": "agentkit.outcomes.OutcomeTracker.record_outcome",
    "اجينتكيت_اوتكوميس_اوتكوم_تراكير_ريكورد_ديسيسيون": "agentkit.outcomes.OutcomeTracker.record_decision",
    "اجينتكيت_بليبوك_بليبوك": "agentkit.playbook.Playbook",
    "اجينتكيت_بليبوك_بليبوك_أضف_رول": "agentkit.playbook.Playbook.add_rule",
    "اجينتكيت_بليبوك_بليبوك_إحصاءات": "agentkit.playbook.Playbook.stats",
    "اجينتكيت_بليبوك_بليبوك_إلى_برومبت_بلوك": "agentkit.playbook.Playbook.to_prompt_block",
    "اجينتكيت_بليبوك_بليبوك_جلب_اكتيف": "agentkit.playbook.Playbook.get_active",
    "اجينتكيت_بليبوك_بليبوك_جلب_رول": "agentkit.playbook.Playbook.get_rule",
    "اجينتكيت_بليبوك_بليبوك_ريجيستير_يفالواتور": "agentkit.playbook.Playbook.register_evaluator",
    "اجينتكيت_بليبوك_بليبوك_كونفيرم_رول": "agentkit.playbook.Playbook.confirm_rule",
    "اجينتكيت_بليبوك_بليبوك_يفالوات": "agentkit.playbook.Playbook.evaluate",
    "اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي": "agentkit.reflexivity.Reflexivity",
    "اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_إحصاءات": "agentkit.reflexivity.Reflexivity.stats",
    "اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_إلى_برومبت_بلوك": "agentkit.reflexivity.Reflexivity.to_prompt_block",
    "اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_حدّث": "agentkit.reflexivity.Reflexivity.update",
    "اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_شاولد_بلوك_بوي": "agentkit.reflexivity.Reflexivity.should_block_buy",
    "اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_شاولد_بلوك_سيل": "agentkit.reflexivity.Reflexivity.should_block_sell",
    "اجينتكيت_سيركويت_سيركويت_بريكير": "agentkit.circuit.CircuitBreaker",
    "اجينتكيت_سيركويت_سيركويت_بريكير_إحصاءات": "agentkit.circuit.CircuitBreaker.stats",
    "اجينتكيت_سيركويت_سيركويت_بريكير_تشيك": "agentkit.circuit.CircuitBreaker.check",
    "اجينتكيت_سيركويت_سيركويت_بريكير_فورك_ريسيت": "agentkit.circuit.CircuitBreaker.force_reset",
    "اجينتكيت_كونتراديكتيون_كونتراديكتيون_ديتيكتور": "agentkit.contradiction.ContradictionDetector",
    "اجينتكيت_كونتراديكتيون_كونتراديكتيون_ديتيكتور_أضف_رول": "agentkit.contradiction.ContradictionDetector.add_rule",
    "اجينتكيت_كونتراديكتيون_كونتراديكتيون_ديتيكتور_اناليز": "agentkit.contradiction.ContradictionDetector.analyze",
    "اجينتكيت_ليسونس_ليسونس_ميموري": "agentkit.lessons.LessonsMemory",
    "اجينتكيت_ليسونس_ليسونس_ميموري_إحصاءات": "agentkit.lessons.LessonsMemory.stats",
    "اجينتكيت_ليسونس_ليسونس_ميموري_إلى_برومبت_بلوك": "agentkit.lessons.LessonsMemory.to_prompt_block",
    "اجينتكيت_ليسونس_ليسونس_ميموري_جلب_توب": "agentkit.lessons.LessonsMemory.get_top",
    "اجينتكيت_ليسونس_ليسونس_ميموري_ريكورد": "agentkit.lessons.LessonsMemory.record",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس": "agentkit.metrics.SelfMetrics",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس_إحصاءات": "agentkit.metrics.SelfMetrics.stats",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس_إلى_برومبت_بلوك": "agentkit.metrics.SelfMetrics.to_prompt_block",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس_جلب_شرط_إحصاءات": "agentkit.metrics.SelfMetrics.get_condition_stats",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس_ريبورت": "agentkit.metrics.SelfMetrics.report",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس_ريكورد_اكتيون": "agentkit.metrics.SelfMetrics.record_action",
    "اجينتكيت_ميتريكس_سيلف_ميتريكس_ريكورد_اوتكوم": "agentkit.metrics.SelfMetrics.record_outcome",
    "اجينتكيت_هوميليتي_يبيستيميك_هوميليتي": "agentkit.humility.EpistemicHumility",
    "اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_إحصاءات": "agentkit.humility.EpistemicHumility.stats",
    "اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_اسيس": "agentkit.humility.EpistemicHumility.assess",
    "اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_ريكورد": "agentkit.humility.EpistemicHumility.record",
}

BITBOT_PRIMITIVES_CONSTS = {
    "اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_KNOWN_ثريشولد": "agentkit.humility.EpistemicHumility.KNOWN_THRESHOLD",
    "اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_RARE_ثريشولد": "agentkit.humility.EpistemicHumility.RARE_THRESHOLD",
}

IMPORT_MODULES = ['agentkit', 'agentkit.circuit', 'agentkit.contradiction', 'agentkit.humility', 'agentkit.lessons', 'agentkit.metrics', 'agentkit.outcomes', 'agentkit.playbook', 'agentkit.reflexivity']
IMPORT_CHECK = r"(?<![\w.])(?:agentkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITBOT_PRIMITIVES_HELP = [
    "# bitbot_primitives - مكتبة agentkit للغة APL",
]

_BITBOT_PRIMITIVES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitbot_primitives_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITBOT_PRIMITIVES_CONSTS:
        return BITBOT_PRIMITIVES_CONSTS[word]
    if word in BITBOT_PRIMITIVES_FUNCS:
        return BITBOT_PRIMITIVES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITBOT_PRIMITIVES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITBOT_PRIMITIVES_TOKEN.sub(_bitbot_primitives_replace, text)
