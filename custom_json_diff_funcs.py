"""مولّد تلقائياً — مكتبة custom_json_diff لـ APL.

مكتبة custom_json_diff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية custom_json_diff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUSTOM_JSON_DIFF_FUNCS = {
    "كستوم_جيسون_ديف_كلي_بويلد_ارجس": "custom_json_diff.cli.build_args",
    "كستوم_جيسون_ديف_كلي_مين": "custom_json_diff.cli.main",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_أضف_شورت_ريف_فور_ريبورت": "custom_json_diff.lib.custom_diff.add_short_ref_for_report",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_بارس_بورلس": "custom_json_diff.lib.custom_diff.parse_purls",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_بيرفورم_بوم_ديف": "custom_json_diff.lib.custom_diff.perform_bom_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_بيرفورم_كساف_ديف": "custom_json_diff.lib.custom_diff.perform_csaf_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_تشيك_ريجيكس": "custom_json_diff.lib.custom_diff.check_regex",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_تشيك_ين_كومونس": "custom_json_diff.lib.custom_diff.check_in_commons",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جسون_إلى_كلاس": "custom_json_diff.lib.custom_diff.json_to_class",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جلب_بوم_ستاتوس": "custom_json_diff.lib.custom_diff.get_bom_status",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جلب_ثانية_بوم_ديف": "custom_json_diff.lib.custom_diff.get_second_bom_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جلب_ثانية_كساف_ديف": "custom_json_diff.lib.custom_diff.get_second_csaf_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جلب_ديف": "custom_json_diff.lib.custom_diff.get_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جلب_فريد_كومبونينتس": "custom_json_diff.lib.custom_diff.get_unique_components",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جلب_كساف_ستاتوس": "custom_json_diff.lib.custom_diff.get_csaf_status",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جينيرات_بوم_ديف": "custom_json_diff.lib.custom_diff.generate_bom_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جينيرات_كاونتس": "custom_json_diff.lib.custom_diff.generate_counts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_جينيرات_كساف_ديف": "custom_json_diff.lib.custom_diff.generate_csaf_diff",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_ريبورت_ريسولتس": "custom_json_diff.lib.custom_diff.report_results",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_سوماريز_بوم_ديفس": "custom_json_diff.lib.custom_diff.summarize_bom_diffs",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_سوماريز_ديف_كاونتس": "custom_json_diff.lib.custom_diff.summarize_diff_counts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_سوماريز_كساف_ديفس": "custom_json_diff.lib.custom_diff.summarize_csaf_diffs",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_صفّي_عند_بوم_بروفيل": "custom_json_diff.lib.custom_diff.filter_on_bom_profile",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_صفّي_قاموس": "custom_json_diff.lib.custom_diff.filter_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كالكولات_بكتس": "custom_json_diff.lib.custom_diff.calculate_pcts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_إنشاء_سيرتش_مفتاح": "custom_json_diff.lib.custom_diff_classes.create_search_key",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_إنشاء_كومب_مفتاح": "custom_json_diff.lib.custom_diff_classes.create_comp_key",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_ادفانسيد_يق_ليستس": "custom_json_diff.lib.custom_diff_classes.advanced_eq_lists",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_اري": "custom_json_diff.lib.custom_diff_classes.Array",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بارس_بوم_قاموس": "custom_json_diff.lib.custom_diff_classes.parse_bom_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديبيندينسي": "custom_json_diff.lib.custom_diff_classes.BomDependency",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديبيندينسي_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.BomDependency.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديبيندينسي_امسح": "custom_json_diff.lib.custom_diff_classes.BomDependency.clear",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديكتس": "custom_json_diff.lib.custom_diff_classes.BomDicts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديكتس_إلى_سوماري": "custom_json_diff.lib.custom_diff_classes.BomDicts.to_summary",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديكتس_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.BomDicts.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديكتس_تقاطع": "custom_json_diff.lib.custom_diff_classes.BomDicts.intersection",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديكتس_جلب_ريفس": "custom_json_diff.lib.custom_diff_classes.BomDicts.get_refs",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_ديكتس_جينيرات_كومب_كاونتس": "custom_json_diff.lib.custom_diff_classes.BomDicts.generate_comp_counts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_سيرفيك": "custom_json_diff.lib.custom_diff_classes.BomService",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_سيرفيك_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.BomService.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_فدر": "custom_json_diff.lib.custom_diff_classes.BomVdr",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_فدر_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.BomVdr.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_فدر_افيكتس": "custom_json_diff.lib.custom_diff_classes.BomVdrAffects",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_فدر_افيكتس_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.BomVdrAffects.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_فدر_امسح": "custom_json_diff.lib.custom_diff_classes.BomVdr.clear",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_كومبونينت": "custom_json_diff.lib.custom_diff_classes.BomComponent",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_بوم_كومبونينت_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.BomComponent.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_تشيك_مفتاح": "custom_json_diff.lib.custom_diff_classes.check_key",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_جلب_كدكسجين_يكسكلوديس": "custom_json_diff.lib.custom_diff_classes.get_cdxgen_excludes",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_خيارات": "custom_json_diff.lib.custom_diff_classes.Options",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_ديدوب_كومبونينتس": "custom_json_diff.lib.custom_diff_classes.dedupe_components",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_فلات_ديكتس": "custom_json_diff.lib.custom_diff_classes.FlatDicts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_فلات_ديكتس_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.FlatDicts.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_فلات_ديكتس_تقاطع": "custom_json_diff.lib.custom_diff_classes.FlatDicts.intersection",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_فلات_ديكتس_صفّي_اوت_مفاتيح": "custom_json_diff.lib.custom_diff_classes.FlatDicts.filter_out_keys",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_فلات_يليمينت": "custom_json_diff.lib.custom_diff_classes.FlatElement",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_فلات_يليمينت_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.FlatElement.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_ديكتس": "custom_json_diff.lib.custom_diff_classes.CsafDicts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_ديكتس_إلى_سوماري": "custom_json_diff.lib.custom_diff_classes.CsafDicts.to_summary",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_ديكتس_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.CsafDicts.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_ديكتس_تقاطع": "custom_json_diff.lib.custom_diff_classes.CsafDicts.intersection",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_ديكتس_جلب_ريفس": "custom_json_diff.lib.custom_diff_classes.CsafDicts.get_refs",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_سكور": "custom_json_diff.lib.custom_diff_classes.CsafScore",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_سكور_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.CsafScore.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_فولنيرابيليتي": "custom_json_diff.lib.custom_diff_classes.CsafVulnerability",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_فولنيرابيليتي_إلى_قاموس": "custom_json_diff.lib.custom_diff_classes.CsafVulnerability.to_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كساف_فولنيرابيليتي_امسح": "custom_json_diff.lib.custom_diff_classes.CsafVulnerability.clear",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_كومبار_فدر_جديد_فيرسيونس": "custom_json_diff.lib.custom_diff_classes.compare_vdr_new_versions",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_وبتيونيد_كلاس": "custom_json_diff.lib.custom_diff_classes.OptionedClass",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_وردير_دوكومينتس": "custom_json_diff.lib.custom_diff_classes.order_documents",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_يق_الو_جديد_بيانات_فدر": "custom_json_diff.lib.custom_diff_classes.eq_allow_new_data_vdr",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_يق_الو_جديد_بيانات_كومب": "custom_json_diff.lib.custom_diff_classes.eq_allow_new_data_comp",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_يمبورت_بوم_ديبيندينسي": "custom_json_diff.lib.custom_diff_classes.import_bom_dependency",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_يمبورت_بوم_قاموس": "custom_json_diff.lib.custom_diff_classes.import_bom_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_يمبورت_فلات_قاموس": "custom_json_diff.lib.custom_diff_classes.import_flat_dict",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كلاسيس_يمبورت_كساف": "custom_json_diff.lib.custom_diff_classes.import_csaf",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_كومبار_ديكتس": "custom_json_diff.lib.custom_diff.compare_dicts",
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_ونباك_ميسك_بيانات": "custom_json_diff.lib.custom_diff.unpack_misc_data",
    "كستوم_جيسون_ديف_ليب_وتيلس_جسون_حمّل": "custom_json_diff.lib.utils.json_load",
    "كستوم_جيسون_ديف_ليب_وتيلس_جسون_فرّغ": "custom_json_diff.lib.utils.json_dump",
    "كستوم_جيسون_ديف_ليب_وتيلس_جلب_رتّب_مفتاح": "custom_json_diff.lib.utils.get_sort_key",
    "كستوم_جيسون_ديف_ليب_وتيلس_جلب_رتّب_مفتاح_قائمة": "custom_json_diff.lib.utils.get_sort_key_list",
    "كستوم_جيسون_ديف_ليب_وتيلس_جلب_مينيمال_كومبونينتس_ليستس": "custom_json_diff.lib.utils.get_minimal_components_lists",
    "كستوم_جيسون_ديف_ليب_وتيلس_رتّب_قائمة": "custom_json_diff.lib.utils.sort_list",
    "كستوم_جيسون_ديف_ليب_وتيلس_رتّب_قاموس": "custom_json_diff.lib.utils.sort_dict",
    "كستوم_جيسون_ديف_ليب_وتيلس_رتّب_قاموس_ليستس": "custom_json_diff.lib.utils.sort_dict_lists",
    "كستوم_جيسون_ديف_ليب_وتيلس_رتّب_هيلبير": "custom_json_diff.lib.utils.sort_helper",
    "كستوم_جيسون_ديف_ليب_وتيلس_ريكورسيف_احذف_يمبتي": "custom_json_diff.lib.utils.recursive_remove_empty",
    "كستوم_جيسون_ديف_ليب_وتيلس_ريندير_بوم_تيمبلات": "custom_json_diff.lib.utils.render_bom_template",
    "كستوم_جيسون_ديف_ليب_وتيلس_ريندير_كساف_تيمبلات": "custom_json_diff.lib.utils.render_csaf_template",
    "كستوم_جيسون_ديف_ليب_وتيلس_ريندير_مينيمال_بوم_تيمبلات": "custom_json_diff.lib.utils.render_minimal_bom_template",
    "كستوم_جيسون_ديف_ليب_وتيلس_صفّي_يمبتي": "custom_json_diff.lib.utils.filter_empty",
    "كستوم_جيسون_ديف_ليب_وتيلس_قسّم_بوم_ريف": "custom_json_diff.lib.utils.split_bom_ref",
    "كستوم_جيسون_ديف_ليب_وتيلس_كومبار_بوم_ريفس": "custom_json_diff.lib.utils.compare_bom_refs",
    "كستوم_جيسون_ديف_ليب_وتيلس_كومبار_تاريخ": "custom_json_diff.lib.utils.compare_date",
    "كستوم_جيسون_ديف_ليب_وتيلس_كومبار_جينيريك": "custom_json_diff.lib.utils.compare_generic",
    "كستوم_جيسون_ديف_ليب_وتيلس_كومبار_ريكومينداتيونس": "custom_json_diff.lib.utils.compare_recommendations",
    "كستوم_جيسون_ديف_ليب_وتيلس_كومبار_فيرسيونس": "custom_json_diff.lib.utils.compare_versions",
    "كستوم_جيسون_ديف_ليب_وتيلس_مانوال_فيرسيون_كومبار": "custom_json_diff.lib.utils.manual_version_compare",
    "كستوم_جيسون_ديف_ليب_وتيلس_مانوال_فيرسيون_كومبار_نويق": "custom_json_diff.lib.utils.manual_version_compare_noeq",
    "كستوم_جيسون_ديف_ليب_وتيلس_ملف_اقرأ": "custom_json_diff.lib.utils.file_read",
    "كستوم_جيسون_ديف_ليب_وتيلس_ملف_اكتب": "custom_json_diff.lib.utils.file_write",
    "كستوم_جيسون_ديف_ليب_وتيلس_يكسبورت_هتمل_ريبورت": "custom_json_diff.lib.utils.export_html_report",
    "كستوم_جيسون_ديف_ليب_وتيلس_يمبورت_إعداد": "custom_json_diff.lib.utils.import_config",
}

CUSTOM_JSON_DIFF_CONSTS = {
    "كستوم_جيسون_ديف_ليب_كوستوم_ديف_TYPE_تشيكينج": "custom_json_diff.lib.custom_diff.TYPE_CHECKING",
    "كستوم_جيسون_ديف_ليب_وتيلس_TYPE_تشيكينج": "custom_json_diff.lib.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['custom_json_diff', 'custom_json_diff.cli', 'custom_json_diff.lib.custom_diff', 'custom_json_diff.lib.custom_diff_classes', 'custom_json_diff.lib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:custom_json_diff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUSTOM_JSON_DIFF_HELP = [
    "# custom_json_diff - مكتبة custom_json_diff للغة APL",
]

_CUSTOM_JSON_DIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _custom_json_diff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUSTOM_JSON_DIFF_CONSTS:
        return CUSTOM_JSON_DIFF_CONSTS[word]
    if word in CUSTOM_JSON_DIFF_FUNCS:
        return CUSTOM_JSON_DIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUSTOM_JSON_DIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUSTOM_JSON_DIFF_TOKEN.sub(_custom_json_diff_replace, text)
