"""مولّد تلقائياً — مكتبة sqlalchemy_easy_softdelete لـ APL.

مكتبة sqlalchemy_easy_softdelete للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_easy_softdelete، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_EASY_SOFTDELETE_FUNCS = {
    "سقلالتشيمي_يسي_سوفتديليت_ميكسين_جينيرات_سوفت_احذف_ميكسين_كلاس": "sqlalchemy_easy_softdelete.mixin.generate_soft_delete_mixin_class",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_اوتير_جوينس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.outer_joins",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_اوتير_جوينس_ين": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.outer_joins_in",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_جوينس_إلى_ويثاوت_يتس_كولومنس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.joins_to_without_its_columns",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_جوينس_حسب_يمين": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.joins_by_right",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_جوينيد_سيكونداري_خيارات": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.joined_secondary_options",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_ريفيرس_إلى_ستاتيمينت_وبجيكتس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.refers_to_statement_objects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_ريوسابل_خيارات": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.reusable_options",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_سيكونداري_كريتيريا": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.secondary_criteria",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_فروم_سكان": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.FromScan",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_فروم_يدس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.from_ids",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_فرومس_ويثاوت_كريتيريا": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.froms_without_criteria",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_كوريلاتيد_فرومس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.correlated_froms",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_كوليكت_فروم": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.collect_from",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_كيب_كريتيريا_وف_ونفيلتيرابل_الياسيس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.keep_criteria_off_unfilterable_aliases",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_لوديد_مابيرس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.loaded_mappers",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_ليستيد_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.listed_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_مابيرس_ين": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.mappers_in",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_مابينج_ريتش": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.mapping_reach",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_نيستيد_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.nested_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_هل_ليستيد": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.is_listed",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_هولدس_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.holds_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_يجير_لوديد_ينتيتيس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.eager_loaded_entities",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_اناليسيس_يمبليسيت_اربط_ليفتس": "sqlalchemy_easy_softdelete.handler.rewriter.analysis.implicit_join_lefts",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_بلان_ذاكرة_مؤقتة": "sqlalchemy_easy_softdelete.handler.rewriter.plan.PlanCache",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_بلان_ذاكرة_مؤقتة_بوت": "sqlalchemy_easy_softdelete.handler.rewriter.plan.PlanCache.put",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_بلان_ذاكرة_مؤقتة_جلب": "sqlalchemy_easy_softdelete.handler.rewriter.plan.PlanCache.get",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_بلان_ذاكرة_مؤقتة_عدد_ونكاتشيبل": "sqlalchemy_easy_softdelete.handler.rewriter.plan.PlanCache.count_uncacheable",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_بلان_ذاكرة_مؤقتة_معلومات": "sqlalchemy_easy_softdelete.handler.rewriter.plan.PlanCache.info",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريسون": "sqlalchemy_easy_softdelete.handler.rewriter.plan.Reason",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_ذاكرة_مؤقتة_معلومات": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteCacheInfo",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_امبينت": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.ambient",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_روت": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.root",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_كيد": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.keyed",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_لاتيرال": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.lateral",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_نيستيد_ين": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.nested_in",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_ونيستيد": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.unnested",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريت_كونتيكست_ين_كتيس": "sqlalchemy_easy_softdelete.handler.rewriter.plan.RewriteContext.in_ctes",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريتير": "sqlalchemy_easy_softdelete.handler.rewriter.plan.Rewriter",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريتير_ريوريت_سيليكت": "sqlalchemy_easy_softdelete.handler.rewriter.plan.Rewriter.rewrite_select",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_ريوريتير_ريوريت_كومباوند_سيليكت": "sqlalchemy_easy_softdelete.handler.rewriter.plan.Rewriter.rewrite_compound_select",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_سيليكت_بلان": "sqlalchemy_easy_softdelete.handler.rewriter.plan.SelectPlan",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_فروم_اناليسيس": "sqlalchemy_easy_softdelete.handler.rewriter.plan.FromAnalysis",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلانير_بلان_سيليكت": "sqlalchemy_easy_softdelete.handler.rewriter.planner.plan_select",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلانير_بلان_فور": "sqlalchemy_easy_softdelete.handler.rewriter.planner.plan_for",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_الياس_كولومن": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.alias_column",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_ديسابليد_سيليكتس_من": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.disabled_selects_of",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_سوفت_احذف_شرط": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.soft_delete_condition",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_سيكونداري_شرط": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.secondary_condition",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_فيلتيرس_الياس": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.filters_alias",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_فيلتيريد_مابيرس_ين": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.filtered_mappers_in",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_كوليكت_تابل": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.collect_table",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_كونفيجوراتيون": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.configuration",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_مابيد_سوبكويري_شرط": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.mapped_subquery_condition",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_هل_ديسابليد": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.is_disabled",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_سوفت_احذف_بوليسي_هل_سوفت_ديليتابل_ينتيتي": "sqlalchemy_easy_softdelete.handler.rewriter.policy.SoftDeletePolicy.is_soft_deletable_entity",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_فونكتيون_ناميد": "sqlalchemy_easy_softdelete.handler.rewriter.policy.function_named",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_هل_نول_كريتيريا": "sqlalchemy_easy_softdelete.handler.rewriter.policy.is_null_criteria",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_ينتيتي_كلاس_من": "sqlalchemy_easy_softdelete.handler.rewriter.policy.entity_class_of",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_ابلي_بلان": "sqlalchemy_easy_softdelete.handler.rewriter.transform.apply_plan",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_بلاك_كوبيس": "sqlalchemy_easy_softdelete.handler.rewriter.transform.place_copies",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_ديسابليد_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.transform.disabled_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_ريوريت_نيستيد_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.transform.rewrite_nested_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_سوفت_احذف_كريتيريا": "sqlalchemy_easy_softdelete.handler.rewriter.transform.SoftDeleteCriteria",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_عند_كوبيس": "sqlalchemy_easy_softdelete.handler.rewriter.transform.on_copies",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_فيلتيريد_انسخ": "sqlalchemy_easy_softdelete.handler.rewriter.transform.filtered_copy",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_ويث_اوتير_اربط_فيلتيرس": "sqlalchemy_easy_softdelete.handler.rewriter.transform.with_outer_join_filters",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_ويث_سيكونداري_كريتيريا": "sqlalchemy_easy_softdelete.handler.rewriter.transform.with_secondary_criteria",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_ويث_كريتيريا": "sqlalchemy_easy_softdelete.handler.rewriter.transform.with_criteria",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_سوفت_احذف_كويري_ريوريتير": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.SoftDeleteQueryRewriter",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_سوفت_احذف_كويري_ريوريتير_ريوريت_ذاكرة_مؤقتة_معلومات": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.SoftDeleteQueryRewriter.rewrite_cache_info",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_سوفت_احذف_كويري_ريوريتير_ريوريت_ستاتيمينت": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.SoftDeleteQueryRewriter.rewrite_statement",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_سوفت_احذف_كويري_ريوريتير_ريوريت_سيليكت": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.SoftDeleteQueryRewriter.rewrite_select",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_سوفت_احذف_كويري_ريوريتير_ريوريت_كومباوند_سيليكت": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.SoftDeleteQueryRewriter.rewrite_compound_select",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_سوفت_احذف_كويري_ريوريتير_ريوريت_لامبدا_يليمينت": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.SoftDeleteQueryRewriter.rewrite_lambda_element",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_أضف_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.add_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_اربط_تارجيت_سيليكتابل": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.join_target_selectable",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_اربط_ليفيس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.join_leaves",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_الياسيد_تابل": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.aliased_table",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_انسخ_سيليكتابل": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.copy_selectable",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_انوتاتيد_ينتيتي": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.annotated_entity",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_بلين": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.plain",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_توب_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.top_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_جوينس_من": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.joins_of",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ريبلاك_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.replace_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ريلاتيونشيب_تارجيت": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.relationship_target",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ريلاتيونشيب_ينتيتي": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.relationship_entity",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_سام_يكسبريسيون": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.same_expression",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_سوبكويري_ين": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.subquery_in",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_سيليكتس_فروم_مابير": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.selects_from_mapper",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_فينال_فرومس_ويثاوت_لودير_خيارات": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.final_froms_without_loader_options",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_كت_روت": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.cte_root",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_كت_لينيج": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.cte_lineage",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_كولومن_بروبيرتي_سيليكتس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.column_property_selects",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ونجراوبيد": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.ungrouped",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ين_بوليمورفيك_الياس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.in_polymorphic_alias",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ينتيتي_وفير": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.entity_over",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_ينير_جوينيد_ليفيس": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.inner_joined_leaves",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_سقلالتشيمي_يسي_سوفتديليت_فعّل_سوفت_احذف_هوك": "sqlalchemy_easy_softdelete.handler.sqlalchemy_easy_softdelete.activate_soft_delete_hook",
    "سقلالتشيمي_يسي_سوفتديليت_هوك_يجنوريد_تابل": "sqlalchemy_easy_softdelete.hook.IgnoredTable",
    "سقلالتشيمي_يسي_سوفتديليت_هوك_يجنوريد_تابل_طابق_اسم": "sqlalchemy_easy_softdelete.hook.IgnoredTable.match_name",
}

SQLALCHEMY_EASY_SOFTDELETE_CONSTS = {
    "سقلالتشيمي_يسي_سوفتديليت_ميكسين_افتراضي_ريوريت_CACHE_SIZE": "sqlalchemy_easy_softdelete.mixin.DEFAULT_REWRITE_CACHE_SIZE",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_افتراضي_ريوريت_CACHE_SIZE": "sqlalchemy_easy_softdelete.handler.rewriter.DEFAULT_REWRITE_CACHE_SIZE",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_TYPE_تشيكينج": "sqlalchemy_easy_softdelete.handler.rewriter.plan.TYPE_CHECKING",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بلان_افتراضي_ريوريت_CACHE_SIZE": "sqlalchemy_easy_softdelete.handler.rewriter.plan.DEFAULT_REWRITE_CACHE_SIZE",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_بوليسي_بيكل_مودول": "sqlalchemy_easy_softdelete.handler.rewriter.policy.PICKLE_MODULE",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_بيكل_مودول": "sqlalchemy_easy_softdelete.handler.rewriter.transform.PICKLE_MODULE",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ترانسفورم_فيلتيريد_MARK": "sqlalchemy_easy_softdelete.handler.rewriter.transform.FILTERED_MARK",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_TYPE_تشيكينج": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.TYPE_CHECKING",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_افتراضي_ريوريت_CACHE_SIZE": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.DEFAULT_REWRITE_CACHE_SIZE",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_ريوريتير_فيلتيريد_MARK": "sqlalchemy_easy_softdelete.handler.rewriter.rewriter.FILTERED_MARK",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_ريوريتير_كلاوسيس_فيلتيريد_MARK": "sqlalchemy_easy_softdelete.handler.rewriter.clauses.FILTERED_MARK",
    "سقلالتشيمي_يسي_سوفتديليت_هاندلير_سقلالتشيمي_يسي_سوفتديليت_افتراضي_ريوريت_CACHE_SIZE": "sqlalchemy_easy_softdelete.handler.sqlalchemy_easy_softdelete.DEFAULT_REWRITE_CACHE_SIZE",
}

IMPORT_MODULES = ['sqlalchemy_easy_softdelete', 'sqlalchemy_easy_softdelete.handler.rewriter', 'sqlalchemy_easy_softdelete.handler.rewriter.analysis', 'sqlalchemy_easy_softdelete.handler.rewriter.clauses', 'sqlalchemy_easy_softdelete.handler.rewriter.plan', 'sqlalchemy_easy_softdelete.handler.rewriter.planner', 'sqlalchemy_easy_softdelete.handler.rewriter.policy', 'sqlalchemy_easy_softdelete.handler.rewriter.rewriter', 'sqlalchemy_easy_softdelete.handler.rewriter.transform', 'sqlalchemy_easy_softdelete.handler.sqlalchemy_easy_softdelete', 'sqlalchemy_easy_softdelete.hook', 'sqlalchemy_easy_softdelete.mixin']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_easy_softdelete)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_EASY_SOFTDELETE_HELP = [
    "# sqlalchemy_easy_softdelete - مكتبة sqlalchemy_easy_softdelete للغة APL",
]

_SQLALCHEMY_EASY_SOFTDELETE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_easy_softdelete_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_EASY_SOFTDELETE_CONSTS:
        return SQLALCHEMY_EASY_SOFTDELETE_CONSTS[word]
    if word in SQLALCHEMY_EASY_SOFTDELETE_FUNCS:
        return SQLALCHEMY_EASY_SOFTDELETE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_EASY_SOFTDELETE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_EASY_SOFTDELETE_TOKEN.sub(_sqlalchemy_easy_softdelete_replace, text)
