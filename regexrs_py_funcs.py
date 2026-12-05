"""مولّد تلقائياً — مكتبة regexrs_py لـ APL.

مكتبة regex_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية regex_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REGEXRS_PY_FUNCS = {
    "ريجيكس_رس_ريجيكس": "regex_rs.Regex",
    "ريجيكس_رس_ريجيكس_الأقصر_طابق": "regex_rs.Regex.shortest_match",
    "ريجيكس_رس_ريجيكس_جد": "regex_rs.Regex.find",
    "ريجيكس_رس_ريجيكس_جد_تكرار": "regex_rs.Regex.find_iter",
    "ريجيكس_رس_ريجيكس_ريبلاسين": "regex_rs.Regex.replacen",
    "ريجيكس_رس_ريجيكس_ريبلاك": "regex_rs.Regex.replace",
    "ريجيكس_رس_ريجيكس_ريبلاك_كل": "regex_rs.Regex.replace_all",
    "ريجيكس_رس_ريجيكس_سبليتن": "regex_rs.Regex.splitn",
    "ريجيكس_رس_ريجيكس_ضبط": "regex_rs.RegexSet",
    "ريجيكس_رس_ريجيكس_ضبط_مطابقات": "regex_rs.RegexSet.matches",
    "ريجيكس_رس_ريجيكس_ضبط_هل_طابق": "regex_rs.RegexSet.is_match",
    "ريجيكس_رس_ريجيكس_ضبط_يمبتي": "regex_rs.RegexSet.empty",
    "ريجيكس_رس_ريجيكس_قسّم": "regex_rs.Regex.split",
    "ريجيكس_رس_ريجيكس_كابتوريس": "regex_rs.Regex.captures",
    "ريجيكس_رس_ريجيكس_كابتوريس_تكرار": "regex_rs.Regex.captures_iter",
    "ريجيكس_رس_ريجيكس_هل_طابق": "regex_rs.Regex.is_match",
    "ريجيكس_رس_سوب_كابتور_مطابقات": "regex_rs.SubCaptureMatches",
    "ريجيكس_رس_ضبط_مطابقات": "regex_rs.SetMatches",
    "ريجيكس_رس_ضبط_مطابقات_تكرار": "regex_rs.SetMatchesIter",
    "ريجيكس_رس_ضبط_مطابقات_ماتشيد": "regex_rs.SetMatches.matched",
    "ريجيكس_رس_ضبط_مطابقات_ماتشيد_أي": "regex_rs.SetMatches.matched_any",
    "ريجيكس_رس_ضبط_مطابقات_ماتشيد_كل": "regex_rs.SetMatches.matched_all",
    "ريجيكس_رس_طابق": "regex_rs.Match",
    "ريجيكس_رس_طابق_هل_يمبتي": "regex_rs.Match.is_empty",
    "ريجيكس_رس_قسّم": "regex_rs.Split",
    "ريجيكس_رس_قسّم_N": "regex_rs.SplitN",
    "ريجيكس_رس_كابتور_مطابقات": "regex_rs.CaptureMatches",
    "ريجيكس_رس_كابتوريس": "regex_rs.Captures",
    "ريجيكس_رس_كابتوريس_اسم": "regex_rs.Captures.name",
    "ريجيكس_رس_كابتوريس_جلب": "regex_rs.Captures.get",
    "ريجيكس_رس_كابتوريس_جلب_طابق": "regex_rs.Captures.get_match",
    "ريجيكس_رس_كابتوريس_يكسباند": "regex_rs.Captures.expand",
    "ريجيكس_رس_كابتوريس_يكستراكت": "regex_rs.Captures.extract",
    "ريجيكس_رس_مطابقات": "regex_rs.Matches",
}

REGEXRS_PY_CONSTS = {
    "ريجيكس_رس_REGEX_فيرسيون": "regex_rs.REGEX_VERSION",
}

IMPORT_MODULES = ['regex_rs']
IMPORT_CHECK = r"(?<![\w.])(?:regex_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REGEXRS_PY_HELP = [
    "# regexrs_py - مكتبة regex_rs للغة APL",
]

_REGEXRS_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _regexrs_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REGEXRS_PY_CONSTS:
        return REGEXRS_PY_CONSTS[word]
    if word in REGEXRS_PY_FUNCS:
        return REGEXRS_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REGEXRS_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REGEXRS_PY_TOKEN.sub(_regexrs_py_replace, text)
