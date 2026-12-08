"""مولّد تلقائياً — مكتبة annotation_parser لـ APL.

مكتبة annotation_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية annotation_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANNOTATION_PARSER_FUNCS = {
    "انوتاتيون_بارسير_ادابتيرس_أساس_ادابتير_أساس_ادابتير": "annotation_parser.adapters.base_adapter.BaseAdapter",
    "انوتاتيون_بارسير_ادابتيرس_أساس_ادابتير_أساس_ادابتير_حمّل": "annotation_parser.adapters.base_adapter.BaseAdapter.load",
    "انوتاتيون_بارسير_ادابتيرس_أساس_ادابتير_أساس_ادابتير_شابيس_إلى_جسون": "annotation_parser.adapters.base_adapter.BaseAdapter.shapes_to_json",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_ريجيستراتيون_ادابتير_ريجيستراتيون": "annotation_parser.adapters.adapter_registration.AdapterRegistration",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_ريجيستراتيون_ادابتير_ريجيستراتيون_جلب_ادابتير": "annotation_parser.adapters.adapter_registration.AdapterRegistration.get_adapter",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_ريجيستراتيون_ادابتير_ريجيستراتيون_ريجيستير_ادابتير": "annotation_parser.adapters.adapter_registration.AdapterRegistration.register_adapter",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_ريجيستراتيون_ادابتير_ريجيستراتيون_قائمة_ادابتيرس": "annotation_parser.adapters.adapter_registration.AdapterRegistration.list_adapters",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_فاكتوري_ادابتير_فاكتوري": "annotation_parser.adapters.adapter_factory.AdapterFactory",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_فاكتوري_ادابتير_فاكتوري_جلب_ادابتير": "annotation_parser.adapters.adapter_factory.AdapterFactory.get_adapter",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_فاكتوري_ادابتير_فاكتوري_ريجيستير_ادابتير": "annotation_parser.adapters.adapter_factory.AdapterFactory.register_adapter",
    "انوتاتيون_بارسير_ادابتيرس_ادابتير_فاكتوري_ادابتير_فاكتوري_قائمة_ادابتيرس": "annotation_parser.adapters.adapter_factory.AdapterFactory.list_adapters",
    "انوتاتيون_بارسير_ادابتيرس_فوك_ادابتير_فوك_ادابتير": "annotation_parser.adapters.voc_adapter.VocAdapter",
    "انوتاتيون_بارسير_ادابتيرس_فوك_ادابتير_فوك_ادابتير_إلى_شاب": "annotation_parser.adapters.voc_adapter.VocAdapter.to_shape",
    "انوتاتيون_بارسير_ادابتيرس_فوك_ادابتير_فوك_ادابتير_حمّل": "annotation_parser.adapters.voc_adapter.VocAdapter.load",
    "انوتاتيون_بارسير_ادابتيرس_فوك_ادابتير_فوك_ادابتير_شاب_إلى_راو": "annotation_parser.adapters.voc_adapter.VocAdapter.shape_to_raw",
    "انوتاتيون_بارسير_ادابتيرس_فوك_ادابتير_فوك_ادابتير_شابيس_إلى_جسون": "annotation_parser.adapters.voc_adapter.VocAdapter.shapes_to_json",
    "انوتاتيون_بارسير_ادابتيرس_كوكو_ادابتير_كوكو_ادابتير": "annotation_parser.adapters.coco_adapter.CocoAdapter",
    "انوتاتيون_بارسير_ادابتيرس_كوكو_ادابتير_كوكو_ادابتير_إلى_شاب": "annotation_parser.adapters.coco_adapter.CocoAdapter.to_shape",
    "انوتاتيون_بارسير_ادابتيرس_كوكو_ادابتير_كوكو_ادابتير_حمّل": "annotation_parser.adapters.coco_adapter.CocoAdapter.load",
    "انوتاتيون_بارسير_ادابتيرس_كوكو_ادابتير_كوكو_ادابتير_شاب_إلى_راو": "annotation_parser.adapters.coco_adapter.CocoAdapter.shape_to_raw",
    "انوتاتيون_بارسير_ادابتيرس_كوكو_ادابتير_كوكو_ادابتير_شابيس_إلى_جسون": "annotation_parser.adapters.coco_adapter.CocoAdapter.shapes_to_json",
    "انوتاتيون_بارسير_ادابتيرس_لابيلم_ادابتير_لابيل_مي_ادابتير": "annotation_parser.adapters.labelme_adapter.LabelMeAdapter",
    "انوتاتيون_بارسير_ادابتيرس_لابيلم_ادابتير_لابيل_مي_ادابتير_حمّل": "annotation_parser.adapters.labelme_adapter.LabelMeAdapter.load",
    "انوتاتيون_بارسير_ادابتيرس_لابيلم_ادابتير_لابيل_مي_ادابتير_شابيس_إلى_جسون": "annotation_parser.adapters.labelme_adapter.LabelMeAdapter.shapes_to_json",
    "انوتاتيون_بارسير_بوبليك_ينومس_ادابتيرس": "annotation_parser.public_enums.Adapters",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_بوسيتيون": "annotation_parser.public_enums.ShapePosition",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_نوع": "annotation_parser.public_enums.ShapeType",
    "انوتاتيون_بارسير_شاب_شاب": "annotation_parser.shape.Shape",
    "انوتاتيون_بارسير_شاب_شاب_جلب": "annotation_parser.shape.Shape.get",
    "انوتاتيون_بارسير_شاب_شاب_ضبط_شيفت_بوينت": "annotation_parser.shape.Shape.set_shift_point",
    "انوتاتيون_بارسير_كور_انوتاتيون_بارسير_انوتاتيون_بارسير": "annotation_parser.core.annotation_parser.AnnotationParser",
    "انوتاتيون_بارسير_كور_انوتاتيون_بارسير_انوتاتيون_بارسير_بارس": "annotation_parser.core.annotation_parser.AnnotationParser.parse",
    "انوتاتيون_بارسير_كور_انوتاتيون_سافير_انوتاتيون_سافير": "annotation_parser.core.annotation_saver.AnnotationSaver",
    "انوتاتيون_بارسير_كور_انوتاتيون_سافير_انوتاتيون_سافير_ساف": "annotation_parser.core.annotation_saver.AnnotationSaver.save",
    "انوتاتيون_بارسير_كور_انوتاتيون_ملف_انوتاتيون_ملف": "annotation_parser.core.annotation_file.AnnotationFile",
    "انوتاتيون_بارسير_كور_انوتاتيون_ملف_انوتاتيون_ملف_بارس": "annotation_parser.core.annotation_file.AnnotationFile.parse",
    "انوتاتيون_بارسير_كور_انوتاتيون_ملف_انوتاتيون_ملف_ساف": "annotation_parser.core.annotation_file.AnnotationFile.save",
    "انوتاتيون_بارسير_موديلس_فوك_موديل_جسون_فوك": "annotation_parser.models.voc_model.JsonVoc",
    "انوتاتيون_بارسير_موديلس_فوك_موديل_جسون_فوك_وبجيكت": "annotation_parser.models.voc_model.JsonVocObject",
    "انوتاتيون_بارسير_موديلس_كوكو_موديل_جسون_كوكو": "annotation_parser.models.coco_model.JsonCoco",
    "انوتاتيون_بارسير_موديلس_كوكو_موديل_جسون_كوكو_انوتاتيون": "annotation_parser.models.coco_model.JsonCocoAnnotation",
    "انوتاتيون_بارسير_موديلس_لابيلم_موديل_جسون_لابيلم": "annotation_parser.models.labelme_model.JsonLabelme",
    "انوتاتيون_بارسير_موديلس_لابيلم_موديل_جسون_لابيلم_شاب": "annotation_parser.models.labelme_model.JsonLabelmeShape",
    "انوتاتيون_بارسير_وتيلس_جيوميتري_إلى_بوينت": "annotation_parser.utils.geometry.to_point",
    "انوتاتيون_بارسير_وتيلس_جيوميتري_إلى_كوردس": "annotation_parser.utils.geometry.to_coords",
    "انوتاتيون_بارسير_وتيلس_جيوميتري_تو_كوردس_إلى_فاور": "annotation_parser.utils.geometry.two_coords_to_four",
}

ANNOTATION_PARSER_CONSTS = {
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_بوسيتيون_LEFT": "annotation_parser.public_enums.ShapePosition.LEFT",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_بوسيتيون_RIGHT": "annotation_parser.public_enums.ShapePosition.RIGHT",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_بوسيتيون_TOP": "annotation_parser.public_enums.ShapePosition.TOP",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_بوسيتيون_بوتوم": "annotation_parser.public_enums.ShapePosition.BOTTOM",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_بوسيتيون_سينتر": "annotation_parser.public_enums.ShapePosition.CENTRE",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_نوع_LINE": "annotation_parser.public_enums.ShapeType.LINE",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_نوع_POINT": "annotation_parser.public_enums.ShapeType.POINT",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_نوع_بوليجون": "annotation_parser.public_enums.ShapeType.POLYGON",
    "انوتاتيون_بارسير_بوبليك_ينومس_شاب_نوع_ريكتانجل": "annotation_parser.public_enums.ShapeType.RECTANGLE",
}

IMPORT_MODULES = ['annotation_parser', 'annotation_parser.adapters.adapter_factory', 'annotation_parser.adapters.adapter_registration', 'annotation_parser.adapters.base_adapter', 'annotation_parser.adapters.coco_adapter', 'annotation_parser.adapters.labelme_adapter', 'annotation_parser.adapters.voc_adapter', 'annotation_parser.api.api', 'annotation_parser.api.parser_api', 'annotation_parser.api.saver_api', 'annotation_parser.api.shapes_api', 'annotation_parser.core.annotation_file', 'annotation_parser.core.annotation_parser', 'annotation_parser.core.annotation_saver', 'annotation_parser.models.coco_model', 'annotation_parser.models.labelme_model', 'annotation_parser.models.voc_model', 'annotation_parser.public_enums', 'annotation_parser.shape', 'annotation_parser.utils.geometry']
IMPORT_CHECK = r"(?<![\w.])(?:annotation_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANNOTATION_PARSER_HELP = [
    "# annotation_parser - مكتبة annotation_parser للغة APL",
]

_ANNOTATION_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _annotation_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANNOTATION_PARSER_CONSTS:
        return ANNOTATION_PARSER_CONSTS[word]
    if word in ANNOTATION_PARSER_FUNCS:
        return ANNOTATION_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANNOTATION_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANNOTATION_PARSER_TOKEN.sub(_annotation_parser_replace, text)
