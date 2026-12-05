"""مولّد تلقائياً — مكتبة simplesat لـ APL.

مكتبة simplesat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplesat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLESAT_FUNCS = {
    "سيمبليسات_باكاج_I_ريبوسيتوري_معلومات": "simplesat.package.IRepositoryInfo",
    "سيمبليسات_باكاج_باكاج_ميتاداتا": "simplesat.package.PackageMetadata",
    "سيمبليسات_باكاج_ريبوسيتوري_باكاج_ميتاداتا": "simplesat.package.RepositoryPackageMetadata",
    "سيمبليسات_باكاج_ريبوسيتوري_معلومات": "simplesat.package.RepositoryInfo",
    "سيمبليسات_باكاج_كونسترينت_كيندس": "simplesat.package.ConstraintKinds",
    "سيمبليسات_بول_بول": "simplesat.pool.Pool",
    "سيمبليسات_بول_بول_أضف_ريبوسيتوري": "simplesat.pool.Pool.add_repository",
    "سيمبليسات_بول_بول_اسم_إلى_باكاجيس": "simplesat.pool.Pool.name_to_packages",
    "سيمبليسات_بول_بول_باكاج_يد": "simplesat.pool.Pool.package_id",
    "سيمبليسات_بول_بول_تكرار_باكاج_يدس": "simplesat.pool.Pool.iter_package_ids",
    "سيمبليسات_بول_بول_تكرار_باكاجيس": "simplesat.pool.Pool.iter_packages",
    "سيمبليسات_بول_بول_موديفي_ريكويريمينت": "simplesat.pool.Pool.modify_requirement",
    "سيمبليسات_بول_بول_وهات_بروفيديس": "simplesat.pool.Pool.what_provides",
    "سيمبليسات_بول_بول_يد_إلى_باكاج": "simplesat.pool.Pool.id_to_package",
    "سيمبليسات_بول_بول_يد_إلى_نص": "simplesat.pool.Pool.id_to_string",
    "سيمبليسات_ترانساكتيون_احذف_وبيراتيون": "simplesat.transaction.RemoveOperation",
    "سيمبليسات_ترانساكتيون_ترانساكتيون": "simplesat.transaction.Transaction",
    "سيمبليسات_ترانساكتيون_ترانساكتيون_إلى_سيمبل_نص": "simplesat.transaction.Transaction.to_simple_string",
    "سيمبليسات_ترانساكتيون_ترانساكتيون_إلى_نص": "simplesat.transaction.Transaction.to_string",
    "سيمبليسات_ترانساكتيون_حدّث_وبيراتيون": "simplesat.transaction.UpdateOperation",
    "سيمبليسات_ترانساكتيون_وبيراتيون": "simplesat.transaction.Operation",
    "سيمبليسات_ترانساكتيون_ينستال_وبيراتيون": "simplesat.transaction.InstallOperation",
    "سيمبليسات_تيست_وتيلس_بارس_باكاج_قائمة": "simplesat.test_utils.parse_package_list",
    "سيمبليسات_تيست_وتيلس_باكاجيس_فروم_ديفينيتيون": "simplesat.test_utils.packages_from_definition",
    "سيمبليسات_تيست_وتيلس_بول_اند_ريبوسيتوري_فروم_باكاجيس": "simplesat.test_utils.pool_and_repository_from_packages",
    "سيمبليسات_تيست_وتيلس_جينيرات_روليس_فور_ريكويريمينت": "simplesat.test_utils.generate_rules_for_requirement",
    "سيمبليسات_تيست_وتيلس_ريبوسيتوري_فاكتوري": "simplesat.test_utils.repository_factory",
    "سيمبليسات_تيست_وتيلس_ريموت_ريبوسيتوري": "simplesat.test_utils.remote_repository",
    "سيمبليسات_تيست_وتيلس_سيناريو": "simplesat.test_utils.Scenario",
    "سيمبليسات_تيست_وتيلس_سيناريو_برينت_سولوتيون": "simplesat.test_utils.Scenario.print_solution",
    "سيمبليسات_تيست_وتيلس_سيناريو_فروم_يامل": "simplesat.test_utils.Scenario.from_yaml",
    "سيمبليسات_تيست_وتيلس_كونستروكت_يامل_نص": "simplesat.test_utils.construct_yaml_str",
    "سيمبليسات_تيست_وتيلس_ينستاليد_ريبوسيتوري": "simplesat.test_utils.installed_repository",
    "سيمبليسات_ديبيندينسي_سولفير_باكاجيس_ار_كونسيستينت": "simplesat.dependency_solver.packages_are_consistent",
    "سيمبليسات_ديبيندينسي_سولفير_باكاجيس_فروم_ريكويريمينتس": "simplesat.dependency_solver.packages_from_requirements",
    "سيمبليسات_ديبيندينسي_سولفير_ديبيندينسي_سولفير": "simplesat.dependency_solver.DependencySolver",
    "سيمبليسات_ديبيندينسي_سولفير_ديبيندينسي_سولفير_سولف": "simplesat.dependency_solver.DependencySolver.solve",
    "سيمبليسات_ديبيندينسي_سولفير_ديبيندينسي_سولفير_سولف_ويث_هينت": "simplesat.dependency_solver.DependencySolver.solve_with_hint",
    "سيمبليسات_ديبيندينسي_سولفير_ريكويريمينتس_ار_ساتيسفيابل": "simplesat.dependency_solver.requirements_are_satisfiable",
    "سيمبليسات_ديبيندينسي_سولفير_ريكويريمينتس_ار_كومبليت": "simplesat.dependency_solver.requirements_are_complete",
    "سيمبليسات_ديبيندينسي_سولفير_ريكويريمينتس_فروم_باكاجيس": "simplesat.dependency_solver.requirements_from_packages",
    "سيمبليسات_ديبيندينسي_سولفير_ساتيسفي_ريكويريمينتس": "simplesat.dependency_solver.satisfy_requirements",
    "سيمبليسات_ديبيندينسي_سولفير_سيمبليفي_ريكويريمينتس": "simplesat.dependency_solver.simplify_requirements",
    "سيمبليسات_ديبيندينسي_سولفير_مينيمال_ونساتيسفيابل_سوبسيت": "simplesat.dependency_solver.minimal_unsatisfiable_subset",
    "سيمبليسات_روليس_جينيراتور_باكاج_رول": "simplesat.rules_generator.PackageRule",
    "سيمبليسات_روليس_جينيراتور_باكاج_رول_إلى_نص": "simplesat.rules_generator.PackageRule.to_string",
    "سيمبليسات_روليس_جينيراتور_رول_نوع": "simplesat.rules_generator.RuleType",
    "سيمبليسات_روليس_جينيراتور_روليس_جينيراتور": "simplesat.rules_generator.RulesGenerator",
    "سيمبليسات_روليس_جينيراتور_روليس_جينيراتور_تكرار_روليس": "simplesat.rules_generator.RulesGenerator.iter_rules",
    "سيمبليسات_ريبوسيتوري_ريبوسيتوري": "simplesat.repository.Repository",
    "سيمبليسات_ريبوسيتوري_ريبوسيتوري_أضف_باكاج": "simplesat.repository.Repository.add_package",
    "سيمبليسات_ريبوسيتوري_ريبوسيتوري_جد_باكاج": "simplesat.repository.Repository.find_package",
    "سيمبليسات_ريبوسيتوري_ريبوسيتوري_جد_باكاجيس": "simplesat.repository.Repository.find_packages",
    "سيمبليسات_ريبوسيتوري_ريبوسيتوري_حدّث": "simplesat.repository.Repository.update",
    "سيمبليسات_ريكويست_جوب_نوع": "simplesat.request.JobType",
    "سيمبليسات_ريكويست_ريكويست": "simplesat.request.Request",
    "سيمبليسات_ريكويست_ريكويست_احذف": "simplesat.request.Request.remove",
    "سيمبليسات_ريكويست_ريكويست_الو_أي": "simplesat.request.Request.allow_any",
    "سيمبليسات_ريكويست_ريكويست_الو_نيوير": "simplesat.request.Request.allow_newer",
    "سيمبليسات_ريكويست_ريكويست_الو_ولدير": "simplesat.request.Request.allow_older",
    "سيمبليسات_ريكويست_ريكويست_سوفت_حدّث": "simplesat.request.Request.soft_update",
    "سيمبليسات_ريكويست_ريكويست_هارد_حدّث": "simplesat.request.Request.hard_update",
    "سيمبليسات_ريكويست_ريكويست_وبجراد": "simplesat.request.Request.upgrade",
    "سيمبليسات_ريكويست_ريكويست_ينستال": "simplesat.request.Request.install",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط": "simplesat.sat.assignment_set.AssignmentSet",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_إلى_قاموس": "simplesat.sat.assignment_set.AssignmentSet.to_dict",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_استهلك_تشانجيلوج": "simplesat.sat.assignment_set.AssignmentSet.consume_changelog",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_انسخ": "simplesat.sat.assignment_set.AssignmentSet.copy",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_جلب": "simplesat.sat.assignment_set.AssignmentSet.get",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_جلب_تشانجيلوج": "simplesat.sat.assignment_set.AssignmentSet.get_changelog",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_عناصر": "simplesat.sat.assignment_set.AssignmentSet.items",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_قيم": "simplesat.sat.assignment_set.AssignmentSet.values",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_قيمة": "simplesat.sat.assignment_set.AssignmentSet.value",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_مفاتيح": "simplesat.sat.assignment_set.AssignmentSet.keys",
    "سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_يتيريتيمس": "simplesat.sat.assignment_set.AssignmentSet.iteritems",
    "سيمبليسات_سات_بوليسي_بوليسي_I_بوليسي": "simplesat.sat.policy.policy.IPolicy",
    "سيمبليسات_سات_بوليسي_بوليسي_I_بوليسي_أضف_ريكويريمينتس": "simplesat.sat.policy.policy.IPolicy.add_requirements",
    "سيمبليسات_سات_بوليسي_بوليسي_I_بوليسي_جلب_التالي_باكاج_يد": "simplesat.sat.policy.policy.IPolicy.get_next_package_id",
    "سيمبليسات_سات_بوليسي_بوليسي_افتراضي_بوليسي": "simplesat.sat.policy.policy.DefaultPolicy",
    "سيمبليسات_سات_بوليسي_بوليسي_افتراضي_بوليسي_أضف_ريكويريمينتس": "simplesat.sat.policy.policy.DefaultPolicy.add_requirements",
    "سيمبليسات_سات_بوليسي_بوليسي_افتراضي_بوليسي_جلب_التالي_باكاج_يد": "simplesat.sat.policy.policy.DefaultPolicy.get_next_package_id",
    "سيمبليسات_سات_بوليسي_بوليسي_بكج_يد_إلى_فيرسيون": "simplesat.sat.policy.policy.pkg_id_to_version",
    "سيمبليسات_سات_بوليسي_بوليسي_لوجير_بوليسي_لوجير": "simplesat.sat.policy.policy_logger.PolicyLogger",
    "سيمبليسات_سات_بوليسي_بوليسي_لوجير_بوليسي_لوجير_أضف_ريكويريمينتس": "simplesat.sat.policy.policy_logger.PolicyLogger.add_requirements",
    "سيمبليسات_سات_بوليسي_بوليسي_لوجير_بوليسي_لوجير_جلب_التالي_باكاج_يد": "simplesat.sat.policy.policy_logger.PolicyLogger.get_next_package_id",
    "سيمبليسات_سات_بوليسي_بوليسي_لوجير_لوجيد_بوليسي": "simplesat.sat.policy.policy_logger.LoggedPolicy",
    "سيمبليسات_سات_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_ونديتيرمينيد_كلاوس_بوليسي": "simplesat.sat.policy.undetermined_clause_policy.UndeterminedClausePolicy",
    "سيمبليسات_سات_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_أضف_ريكويريمينتس": "simplesat.sat.policy.undetermined_clause_policy.UndeterminedClausePolicy.add_requirements",
    "سيمبليسات_سات_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_جلب_التالي_باكاج_يد": "simplesat.sat.policy.undetermined_clause_policy.UndeterminedClausePolicy.get_next_package_id",
    "سيمبليسات_سات_كلاوس_كلاوس": "simplesat.sat.clause.Clause",
    "سيمبليسات_سات_كلاوس_كلاوس_ريواتش": "simplesat.sat.clause.Clause.rewatch",
    "سيمبليسات_سات_كلاوس_كلاوس_كالكولات_ريسون": "simplesat.sat.clause.Clause.calculate_reason",
    "سيمبليسات_سات_كلاوس_كونسترينت": "simplesat.sat.clause.Constraint",
    "سيمبليسات_سات_مينيسات_UNSAT": "simplesat.sat.minisat.UNSAT",
    "سيمبليسات_سات_مينيسات_UNSAT_إلى_نص": "simplesat.sat.minisat.UNSAT.to_string",
    "سيمبليسات_سات_مينيسات_UNSAT_كلاوس_تريل": "simplesat.sat.minisat.UNSAT.clause_trail",
    "سيمبليسات_سات_مينيسات_UNSAT_كلاوس_ريكويريمينتس": "simplesat.sat.minisat.UNSAT.clause_requirements",
    "سيمبليسات_سات_مينيسات_UNSAT_نص_فروم_كلاوسيس": "simplesat.sat.minisat.UNSAT.string_from_clauses",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير": "simplesat.sat.minisat.MiniSATSolver",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_أضف_كلاوس": "simplesat.sat.minisat.MiniSATSolver.add_clause",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_اسوم": "simplesat.sat.minisat.MiniSATSolver.assume",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_اناليز": "simplesat.sat.minisat.MiniSATSolver.analyze",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_بروباجات": "simplesat.sat.minisat.MiniSATSolver.propagate",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_ريكورد": "simplesat.sat.minisat.MiniSATSolver.record",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_سيرتش": "simplesat.sat.minisat.MiniSATSolver.search",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_فاليدات": "simplesat.sat.minisat.MiniSATSolver.validate",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_فروم_روليس": "simplesat.sat.minisat.MiniSATSolver.from_rules",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_كانسيل": "simplesat.sat.minisat.MiniSATSolver.cancel",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_كانسيل_ونتيل": "simplesat.sat.minisat.MiniSATSolver.cancel_until",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_وندو_واحد": "simplesat.sat.minisat.MiniSATSolver.undo_one",
    "سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_ينكويوي": "simplesat.sat.minisat.MiniSATSolver.enqueue",
    "سيمبليسات_سات_هل_ساتيسفيابل": "simplesat.sat.is_satisfiable",
    "سيمبليسات_كومبوت_ديبيندينسيس_كومبوت_اعكس_ديبيندينسيس": "simplesat.compute_dependencies.compute_reverse_dependencies",
    "سيمبليسات_كومبوت_ديبيندينسيس_كومبوت_ديبيندينسيس": "simplesat.compute_dependencies.compute_dependencies",
    "سيمبليسات_كومبوت_ديبيندينسيس_كومبوت_ليف_باكاجيس": "simplesat.compute_dependencies.compute_leaf_packages",
    "سيمبليسات_كونسترينتس_بارسير_GEQ_توكين": "simplesat.constraints.parser.GEQToken",
    "سيمبليسات_كونسترينتس_بارسير_GT_توكين": "simplesat.constraints.parser.GTToken",
    "سيمبليسات_كونسترينتس_بارسير_LEQ_توكين": "simplesat.constraints.parser.LEQToken",
    "سيمبليسات_كونسترينتس_بارسير_LT_توكين": "simplesat.constraints.parser.LTToken",
    "سيمبليسات_كونسترينتس_بارسير_أي_توكين": "simplesat.constraints.parser.AnyToken",
    "سيمبليسات_كونسترينتس_بارسير_توكين": "simplesat.constraints.parser.Token",
    "سيمبليسات_كونسترينتس_بارسير_ديستريبوتيون_اسم_توكين": "simplesat.constraints.parser.DistributionNameToken",
    "سيمبليسات_كونسترينتس_بارسير_فاصلة_توكين": "simplesat.constraints.parser.CommaToken",
    "سيمبليسات_كونسترينتس_بارسير_فيرسيون_توكين": "simplesat.constraints.parser.VersionToken",
    "سيمبليسات_كونسترينتس_بارسير_كومباريسون_توكين": "simplesat.constraints.parser.ComparisonToken",
    "سيمبليسات_كونسترينتس_بارسير_نوت_توكين": "simplesat.constraints.parser.NotToken",
    "سيمبليسات_كونسترينتس_بارسير_يكوال_توكين": "simplesat.constraints.parser.EqualToken",
    "سيمبليسات_كونسترينتس_بارسير_ينبكج_وبستريم_طابق_توكين": "simplesat.constraints.parser.EnpkgUpstreamMatchToken",
    "سيمبليسات_كونسترينتس_باكاج_بارسير_باكاج_إلى_بريتي_نص": "simplesat.constraints.package_parser.package_to_pretty_string",
    "سيمبليسات_كونسترينتس_باكاج_بارسير_بريتي_باكاج_نص_بارسير": "simplesat.constraints.package_parser.PrettyPackageStringParser",
    "سيمبليسات_كونسترينتس_باكاج_بارسير_بريتي_باكاج_نص_بارسير_بارس": "simplesat.constraints.package_parser.PrettyPackageStringParser.parse",
    "سيمبليسات_كونسترينتس_باكاج_بارسير_بريتي_باكاج_نص_بارسير_بارس_إلى_باكاج": "simplesat.constraints.package_parser.PrettyPackageStringParser.parse_to_package",
    "سيمبليسات_كونسترينتس_باكاج_بارسير_كونسترينتس_إلى_بريتي_سترينجس": "simplesat.constraints.package_parser.constraints_to_pretty_strings",
    "سيمبليسات_كونسترينتس_ريكويريمينت_بارس_باكاج_فول_اسم": "simplesat.constraints.requirement.parse_package_full_name",
    "سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت": "simplesat.constraints.requirement.Requirement",
    "سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_إلى_كونسترينتس": "simplesat.constraints.requirement.Requirement.to_constraints",
    "سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_فروم_باكاج_نص": "simplesat.constraints.requirement.Requirement.from_package_string",
    "سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_فروم_كونسترينتس": "simplesat.constraints.requirement.Requirement.from_constraints",
    "سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_مطابقات": "simplesat.constraints.requirement.Requirement.matches",
    "سيمبليسات_كونسترينتس_ريكويريمينت_كونفليكت_ريكويريمينت": "simplesat.constraints.requirement.ConflictRequirement",
    "سيمبليسات_كونسترينتس_ريكويريمينت_ينستال_ريكويريمينت": "simplesat.constraints.requirement.InstallRequirement",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_LEQ_LEAST_UPPER_BOUND": "simplesat.constraints.constraint_modifiers.LEQ_LEAST_UPPER_BOUND",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_أي": "simplesat.constraints.constraint_modifiers.Any_",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_اس_ضبط": "simplesat.constraints.constraint_modifiers.as_set",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس": "simplesat.constraints.constraint_modifiers.ConstraintModifiers",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس_احذف": "simplesat.constraints.constraint_modifiers.ConstraintModifiers.remove",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس_اسديكت": "simplesat.constraints.constraint_modifiers.ConstraintModifiers.asdict",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس_حدّث": "simplesat.constraints.constraint_modifiers.ConstraintModifiers.update",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_موديفي_ريكويريمينت": "simplesat.constraints.constraint_modifiers.modify_requirement",
    "سيمبليسات_كونسترينتس_كيندس_GEQ": "simplesat.constraints.kinds.GEQ",
    "سيمبليسات_كونسترينتس_كيندس_GEQ_مطابقات": "simplesat.constraints.kinds.GEQ.matches",
    "سيمبليسات_كونسترينتس_كيندس_GT": "simplesat.constraints.kinds.GT",
    "سيمبليسات_كونسترينتس_كيندس_GT_مطابقات": "simplesat.constraints.kinds.GT.matches",
    "سيمبليسات_كونسترينتس_كيندس_I_فيرسيون_كونسترينت": "simplesat.constraints.kinds.IVersionConstraint",
    "سيمبليسات_كونسترينتس_كيندس_I_كونسترينت": "simplesat.constraints.kinds.IConstraint",
    "سيمبليسات_كونسترينتس_كيندس_I_كونسترينت_مطابقات": "simplesat.constraints.kinds.IConstraint.matches",
    "سيمبليسات_كونسترينتس_كيندس_LEQ": "simplesat.constraints.kinds.LEQ",
    "سيمبليسات_كونسترينتس_كيندس_LEQ_مطابقات": "simplesat.constraints.kinds.LEQ.matches",
    "سيمبليسات_كونسترينتس_كيندس_LT": "simplesat.constraints.kinds.LT",
    "سيمبليسات_كونسترينتس_كيندس_LT_مطابقات": "simplesat.constraints.kinds.LT.matches",
    "سيمبليسات_كونسترينتس_كيندس_أي": "simplesat.constraints.kinds.Any",
    "سيمبليسات_كونسترينتس_كيندس_أي_مطابقات": "simplesat.constraints.kinds.Any.matches",
    "سيمبليسات_كونسترينتس_كيندس_نوت": "simplesat.constraints.kinds.Not",
    "سيمبليسات_كونسترينتس_كيندس_نوت_مطابقات": "simplesat.constraints.kinds.Not.matches",
    "سيمبليسات_كونسترينتس_كيندس_يكوال": "simplesat.constraints.kinds.Equal",
    "سيمبليسات_كونسترينتس_كيندس_يكوال_مطابقات": "simplesat.constraints.kinds.Equal.matches",
    "سيمبليسات_كونسترينتس_كيندس_ينبكج_وبستريم_طابق": "simplesat.constraints.kinds.EnpkgUpstreamMatch",
    "سيمبليسات_كونسترينتس_كيندس_ينبكج_وبستريم_طابق_مطابقات": "simplesat.constraints.kinds.EnpkgUpstreamMatch.matches",
    "سيمبليسات_كونسترينتس_مولتي_مولتي_كونسترينتس": "simplesat.constraints.multi.MultiConstraints",
    "سيمبليسات_كونسترينتس_مولتي_مولتي_كونسترينتس_مطابقات": "simplesat.constraints.multi.MultiConstraints.matches",
    "سيمبليسات_وتيلس_جراف_باكاج_ليت_ديبيندينسي_جراف": "simplesat.utils.graph.package_lit_dependency_graph",
    "سيمبليسات_وتيلس_جراف_باكتراك": "simplesat.utils.graph.backtrack",
    "سيمبليسات_وتيلس_جراف_بريدث_أول_سيرتش": "simplesat.utils.graph.breadth_first_search",
    "سيمبليسات_وتيلس_جراف_ترانسيتيف_نيغبورس": "simplesat.utils.graph.transitive_neighbors",
    "سيمبليسات_وتيلس_جراف_توبوسورت": "simplesat.utils.graph.toposort",
    "سيمبليسات_وتيلس_جراف_كونيكتيد_نوديس": "simplesat.utils.graph.connected_nodes",
    "سيمبليسات_وتيلس_مكدتيمب": "simplesat.utils.mkdtemp",
    "سيمبليسات_يرورس_ساتيسفيابيليتي_خطأ": "simplesat.errors.SatisfiabilityError",
    "سيمبليسات_يرورس_ساتيسفيابيليتي_خطأ_ويث_هينت": "simplesat.errors.SatisfiabilityErrorWithHint",
    "سيمبليسات_يرورس_سولفير_استثناء": "simplesat.errors.SolverException",
    "سيمبليسات_يرورس_ميسينج_كونفليكتس": "simplesat.errors.MissingConflicts",
    "سيمبليسات_يرورس_ميسينج_ينستال_ريكويريس": "simplesat.errors.MissingInstallRequires",
    "سيمبليسات_يرورس_نو_باكاج_فاوند": "simplesat.errors.NoPackageFound",
    "سيمبليسات_يرورس_ونيكسبيكتيدلي_ساتيسفيابل": "simplesat.errors.UnexpectedlySatisfiable",
    "سيمبليسات_يرورس_ينفاليد_ديبيندينسي_نص": "simplesat.errors.InvalidDependencyString",
    "سيمبليسات_يرورس_ينفاليد_كونسترينت": "simplesat.errors.InvalidConstraint",
    "سيمبليسات_يكسامبليس_فان_دير_وايردين_فان_دير_وايردين": "simplesat.examples.van_der_waerden.van_der_waerden",
}

SIMPLESAT_CONSTS = {
    "سيمبليسات_تيست_بيانات_HERE": "simplesat.test_data.HERE",
    "سيمبليسات_تيست_بيانات_NUMPY_INDEX": "simplesat.test_data.NUMPY_INDEX",
    "سيمبليسات_تيست_بيانات_ينديسيس_DIR": "simplesat.test_data.INDICES_DIR",
    "سيمبليسات_تيست_وتيلس_HERE": "simplesat.test_utils.HERE",
    "سيمبليسات_روليس_جينيراتور_يندينت": "simplesat.rules_generator.INDENT",
    "سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_MAX_BUILD": "simplesat.constraints.constraint_modifiers.MAX_BUILD",
}

IMPORT_MODULES = ['simplesat', 'simplesat.compute_dependencies', 'simplesat.constraints.constraint_modifiers', 'simplesat.constraints.kinds', 'simplesat.constraints.multi', 'simplesat.constraints.package_parser', 'simplesat.constraints.parser', 'simplesat.constraints.requirement', 'simplesat.dependency_solver', 'simplesat.errors', 'simplesat.examples.van_der_waerden', 'simplesat.package', 'simplesat.pool', 'simplesat.repository', 'simplesat.request', 'simplesat.rules_generator', 'simplesat.sat', 'simplesat.sat.assignment_set', 'simplesat.sat.clause', 'simplesat.sat.minisat', 'simplesat.sat.policy.policy', 'simplesat.sat.policy.policy_logger', 'simplesat.sat.policy.undetermined_clause_policy', 'simplesat.test_data', 'simplesat.test_utils', 'simplesat.transaction', 'simplesat.utils', 'simplesat.utils.graph', 'simplesat.utils.timed_context']
IMPORT_CHECK = r"(?<![\w.])(?:simplesat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLESAT_HELP = [
    "# simplesat - مكتبة simplesat للغة APL",
]

_SIMPLESAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simplesat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLESAT_CONSTS:
        return SIMPLESAT_CONSTS[word]
    if word in SIMPLESAT_FUNCS:
        return SIMPLESAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLESAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLESAT_TOKEN.sub(_simplesat_replace, text)
