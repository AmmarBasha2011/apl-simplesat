Last updated: 2026-12-05

# مكتبة simplesat للغة APL

مكتبة simplesat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `simplesat`.

## التثبيت

```
عمار مكتبة تحميل simplesat
```

أو من داخل مشروعك:

```apl
استورد simplesat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `simplesat`، فلازم تكون متسطبة:

```
pip install simplesat
```

## الكلمات اللي بتضيفها

**193 عنصراً عربياً** (الدوال: 187، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبليسات_باكاج_I_ريبوسيتوري_معلومات` | `simplesat.package.IRepositoryInfo` | دالة |
| `سيمبليسات_باكاج_باكاج_ميتاداتا` | `simplesat.package.PackageMetadata` | دالة |
| `سيمبليسات_باكاج_ريبوسيتوري_باكاج_ميتاداتا` | `simplesat.package.RepositoryPackageMetadata` | دالة |
| `سيمبليسات_باكاج_ريبوسيتوري_معلومات` | `simplesat.package.RepositoryInfo` | دالة |
| `سيمبليسات_باكاج_كونسترينت_كيندس` | `simplesat.package.ConstraintKinds` | دالة |
| `سيمبليسات_بول_بول` | `simplesat.pool.Pool` | دالة |
| `سيمبليسات_بول_بول_أضف_ريبوسيتوري` | `simplesat.pool.Pool.add_repository` | دالة |
| `سيمبليسات_بول_بول_اسم_إلى_باكاجيس` | `simplesat.pool.Pool.name_to_packages` | دالة |
| `سيمبليسات_بول_بول_باكاج_يد` | `simplesat.pool.Pool.package_id` | دالة |
| `سيمبليسات_بول_بول_تكرار_باكاج_يدس` | `simplesat.pool.Pool.iter_package_ids` | دالة |
| `سيمبليسات_بول_بول_تكرار_باكاجيس` | `simplesat.pool.Pool.iter_packages` | دالة |
| `سيمبليسات_بول_بول_موديفي_ريكويريمينت` | `simplesat.pool.Pool.modify_requirement` | دالة |
| `سيمبليسات_بول_بول_وهات_بروفيديس` | `simplesat.pool.Pool.what_provides` | دالة |
| `سيمبليسات_بول_بول_يد_إلى_باكاج` | `simplesat.pool.Pool.id_to_package` | دالة |
| `سيمبليسات_بول_بول_يد_إلى_نص` | `simplesat.pool.Pool.id_to_string` | دالة |
| `سيمبليسات_ترانساكتيون_احذف_وبيراتيون` | `simplesat.transaction.RemoveOperation` | دالة |
| `سيمبليسات_ترانساكتيون_ترانساكتيون` | `simplesat.transaction.Transaction` | دالة |
| `سيمبليسات_ترانساكتيون_ترانساكتيون_إلى_سيمبل_نص` | `simplesat.transaction.Transaction.to_simple_string` | دالة |
| `سيمبليسات_ترانساكتيون_ترانساكتيون_إلى_نص` | `simplesat.transaction.Transaction.to_string` | دالة |
| `سيمبليسات_ترانساكتيون_حدّث_وبيراتيون` | `simplesat.transaction.UpdateOperation` | دالة |
| `سيمبليسات_ترانساكتيون_وبيراتيون` | `simplesat.transaction.Operation` | دالة |
| `سيمبليسات_ترانساكتيون_ينستال_وبيراتيون` | `simplesat.transaction.InstallOperation` | دالة |
| `سيمبليسات_تيست_وتيلس_بارس_باكاج_قائمة` | `simplesat.test_utils.parse_package_list` | دالة |
| `سيمبليسات_تيست_وتيلس_باكاجيس_فروم_ديفينيتيون` | `simplesat.test_utils.packages_from_definition` | دالة |
| `سيمبليسات_تيست_وتيلس_بول_اند_ريبوسيتوري_فروم_باكاجيس` | `simplesat.test_utils.pool_and_repository_from_packages` | دالة |
| `سيمبليسات_تيست_وتيلس_جينيرات_روليس_فور_ريكويريمينت` | `simplesat.test_utils.generate_rules_for_requirement` | دالة |
| `سيمبليسات_تيست_وتيلس_ريبوسيتوري_فاكتوري` | `simplesat.test_utils.repository_factory` | دالة |
| `سيمبليسات_تيست_وتيلس_ريموت_ريبوسيتوري` | `simplesat.test_utils.remote_repository` | دالة |
| `سيمبليسات_تيست_وتيلس_سيناريو` | `simplesat.test_utils.Scenario` | دالة |
| `سيمبليسات_تيست_وتيلس_سيناريو_برينت_سولوتيون` | `simplesat.test_utils.Scenario.print_solution` | دالة |
| `سيمبليسات_تيست_وتيلس_سيناريو_فروم_يامل` | `simplesat.test_utils.Scenario.from_yaml` | دالة |
| `سيمبليسات_تيست_وتيلس_كونستروكت_يامل_نص` | `simplesat.test_utils.construct_yaml_str` | دالة |
| `سيمبليسات_تيست_وتيلس_ينستاليد_ريبوسيتوري` | `simplesat.test_utils.installed_repository` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_باكاجيس_ار_كونسيستينت` | `simplesat.dependency_solver.packages_are_consistent` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_باكاجيس_فروم_ريكويريمينتس` | `simplesat.dependency_solver.packages_from_requirements` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ديبيندينسي_سولفير` | `simplesat.dependency_solver.DependencySolver` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ديبيندينسي_سولفير_سولف` | `simplesat.dependency_solver.DependencySolver.solve` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ديبيندينسي_سولفير_سولف_ويث_هينت` | `simplesat.dependency_solver.DependencySolver.solve_with_hint` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ريكويريمينتس_ار_ساتيسفيابل` | `simplesat.dependency_solver.requirements_are_satisfiable` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ريكويريمينتس_ار_كومبليت` | `simplesat.dependency_solver.requirements_are_complete` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ريكويريمينتس_فروم_باكاجيس` | `simplesat.dependency_solver.requirements_from_packages` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_ساتيسفي_ريكويريمينتس` | `simplesat.dependency_solver.satisfy_requirements` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_سيمبليفي_ريكويريمينتس` | `simplesat.dependency_solver.simplify_requirements` | دالة |
| `سيمبليسات_ديبيندينسي_سولفير_مينيمال_ونساتيسفيابل_سوبسيت` | `simplesat.dependency_solver.minimal_unsatisfiable_subset` | دالة |
| `سيمبليسات_روليس_جينيراتور_باكاج_رول` | `simplesat.rules_generator.PackageRule` | دالة |
| `سيمبليسات_روليس_جينيراتور_باكاج_رول_إلى_نص` | `simplesat.rules_generator.PackageRule.to_string` | دالة |
| `سيمبليسات_روليس_جينيراتور_رول_نوع` | `simplesat.rules_generator.RuleType` | دالة |
| `سيمبليسات_روليس_جينيراتور_روليس_جينيراتور` | `simplesat.rules_generator.RulesGenerator` | دالة |
| `سيمبليسات_روليس_جينيراتور_روليس_جينيراتور_تكرار_روليس` | `simplesat.rules_generator.RulesGenerator.iter_rules` | دالة |
| `سيمبليسات_ريبوسيتوري_ريبوسيتوري` | `simplesat.repository.Repository` | دالة |
| `سيمبليسات_ريبوسيتوري_ريبوسيتوري_أضف_باكاج` | `simplesat.repository.Repository.add_package` | دالة |
| `سيمبليسات_ريبوسيتوري_ريبوسيتوري_جد_باكاج` | `simplesat.repository.Repository.find_package` | دالة |
| `سيمبليسات_ريبوسيتوري_ريبوسيتوري_جد_باكاجيس` | `simplesat.repository.Repository.find_packages` | دالة |
| `سيمبليسات_ريبوسيتوري_ريبوسيتوري_حدّث` | `simplesat.repository.Repository.update` | دالة |
| `سيمبليسات_ريكويست_جوب_نوع` | `simplesat.request.JobType` | دالة |
| `سيمبليسات_ريكويست_ريكويست` | `simplesat.request.Request` | دالة |
| `سيمبليسات_ريكويست_ريكويست_احذف` | `simplesat.request.Request.remove` | دالة |
| `سيمبليسات_ريكويست_ريكويست_الو_أي` | `simplesat.request.Request.allow_any` | دالة |
| `سيمبليسات_ريكويست_ريكويست_الو_نيوير` | `simplesat.request.Request.allow_newer` | دالة |
| `سيمبليسات_ريكويست_ريكويست_الو_ولدير` | `simplesat.request.Request.allow_older` | دالة |
| `سيمبليسات_ريكويست_ريكويست_سوفت_حدّث` | `simplesat.request.Request.soft_update` | دالة |
| `سيمبليسات_ريكويست_ريكويست_هارد_حدّث` | `simplesat.request.Request.hard_update` | دالة |
| `سيمبليسات_ريكويست_ريكويست_وبجراد` | `simplesat.request.Request.upgrade` | دالة |
| `سيمبليسات_ريكويست_ريكويست_ينستال` | `simplesat.request.Request.install` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط` | `simplesat.sat.assignment_set.AssignmentSet` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_إلى_قاموس` | `simplesat.sat.assignment_set.AssignmentSet.to_dict` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_استهلك_تشانجيلوج` | `simplesat.sat.assignment_set.AssignmentSet.consume_changelog` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_انسخ` | `simplesat.sat.assignment_set.AssignmentSet.copy` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_جلب` | `simplesat.sat.assignment_set.AssignmentSet.get` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_جلب_تشانجيلوج` | `simplesat.sat.assignment_set.AssignmentSet.get_changelog` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_عناصر` | `simplesat.sat.assignment_set.AssignmentSet.items` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_قيم` | `simplesat.sat.assignment_set.AssignmentSet.values` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_قيمة` | `simplesat.sat.assignment_set.AssignmentSet.value` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_مفاتيح` | `simplesat.sat.assignment_set.AssignmentSet.keys` | دالة |
| `سيمبليسات_سات_اسيجنمينت_ضبط_اسيجنمينت_ضبط_يتيريتيمس` | `simplesat.sat.assignment_set.AssignmentSet.iteritems` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_I_بوليسي` | `simplesat.sat.policy.policy.IPolicy` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_I_بوليسي_أضف_ريكويريمينتس` | `simplesat.sat.policy.policy.IPolicy.add_requirements` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_I_بوليسي_جلب_التالي_باكاج_يد` | `simplesat.sat.policy.policy.IPolicy.get_next_package_id` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_افتراضي_بوليسي` | `simplesat.sat.policy.policy.DefaultPolicy` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_افتراضي_بوليسي_أضف_ريكويريمينتس` | `simplesat.sat.policy.policy.DefaultPolicy.add_requirements` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_افتراضي_بوليسي_جلب_التالي_باكاج_يد` | `simplesat.sat.policy.policy.DefaultPolicy.get_next_package_id` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_بكج_يد_إلى_فيرسيون` | `simplesat.sat.policy.policy.pkg_id_to_version` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_لوجير_بوليسي_لوجير` | `simplesat.sat.policy.policy_logger.PolicyLogger` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_لوجير_بوليسي_لوجير_أضف_ريكويريمينتس` | `simplesat.sat.policy.policy_logger.PolicyLogger.add_requirements` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_لوجير_بوليسي_لوجير_جلب_التالي_باكاج_يد` | `simplesat.sat.policy.policy_logger.PolicyLogger.get_next_package_id` | دالة |
| `سيمبليسات_سات_بوليسي_بوليسي_لوجير_لوجيد_بوليسي` | `simplesat.sat.policy.policy_logger.LoggedPolicy` | دالة |
| `سيمبليسات_سات_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_ونديتيرمينيد_كلاوس_بوليسي` | `simplesat.sat.policy.undetermined_clause_policy.UndeterminedClausePolicy` | دالة |
| `سيمبليسات_سات_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_أضف_ريكويريمينتس` | `simplesat.sat.policy.undetermined_clause_policy.UndeterminedClausePolicy.add_requirements` | دالة |
| `سيمبليسات_سات_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_ونديتيرمينيد_كلاوس_بوليسي_جلب_التالي_باكاج_يد` | `simplesat.sat.policy.undetermined_clause_policy.UndeterminedClausePolicy.get_next_package_id` | دالة |
| `سيمبليسات_سات_كلاوس_كلاوس` | `simplesat.sat.clause.Clause` | دالة |
| `سيمبليسات_سات_كلاوس_كلاوس_ريواتش` | `simplesat.sat.clause.Clause.rewatch` | دالة |
| `سيمبليسات_سات_كلاوس_كلاوس_كالكولات_ريسون` | `simplesat.sat.clause.Clause.calculate_reason` | دالة |
| `سيمبليسات_سات_كلاوس_كونسترينت` | `simplesat.sat.clause.Constraint` | دالة |
| `سيمبليسات_سات_مينيسات_UNSAT` | `simplesat.sat.minisat.UNSAT` | دالة |
| `سيمبليسات_سات_مينيسات_UNSAT_إلى_نص` | `simplesat.sat.minisat.UNSAT.to_string` | دالة |
| `سيمبليسات_سات_مينيسات_UNSAT_كلاوس_تريل` | `simplesat.sat.minisat.UNSAT.clause_trail` | دالة |
| `سيمبليسات_سات_مينيسات_UNSAT_كلاوس_ريكويريمينتس` | `simplesat.sat.minisat.UNSAT.clause_requirements` | دالة |
| `سيمبليسات_سات_مينيسات_UNSAT_نص_فروم_كلاوسيس` | `simplesat.sat.minisat.UNSAT.string_from_clauses` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير` | `simplesat.sat.minisat.MiniSATSolver` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_أضف_كلاوس` | `simplesat.sat.minisat.MiniSATSolver.add_clause` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_اسوم` | `simplesat.sat.minisat.MiniSATSolver.assume` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_اناليز` | `simplesat.sat.minisat.MiniSATSolver.analyze` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_بروباجات` | `simplesat.sat.minisat.MiniSATSolver.propagate` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_ريكورد` | `simplesat.sat.minisat.MiniSATSolver.record` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_سيرتش` | `simplesat.sat.minisat.MiniSATSolver.search` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_فاليدات` | `simplesat.sat.minisat.MiniSATSolver.validate` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_فروم_روليس` | `simplesat.sat.minisat.MiniSATSolver.from_rules` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_كانسيل` | `simplesat.sat.minisat.MiniSATSolver.cancel` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_كانسيل_ونتيل` | `simplesat.sat.minisat.MiniSATSolver.cancel_until` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_وندو_واحد` | `simplesat.sat.minisat.MiniSATSolver.undo_one` | دالة |
| `سيمبليسات_سات_مينيسات_ميني_SAT_سولفير_ينكويوي` | `simplesat.sat.minisat.MiniSATSolver.enqueue` | دالة |
| `سيمبليسات_سات_هل_ساتيسفيابل` | `simplesat.sat.is_satisfiable` | دالة |
| `سيمبليسات_كومبوت_ديبيندينسيس_كومبوت_اعكس_ديبيندينسيس` | `simplesat.compute_dependencies.compute_reverse_dependencies` | دالة |
| `سيمبليسات_كومبوت_ديبيندينسيس_كومبوت_ديبيندينسيس` | `simplesat.compute_dependencies.compute_dependencies` | دالة |
| `سيمبليسات_كومبوت_ديبيندينسيس_كومبوت_ليف_باكاجيس` | `simplesat.compute_dependencies.compute_leaf_packages` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_GEQ_توكين` | `simplesat.constraints.parser.GEQToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_GT_توكين` | `simplesat.constraints.parser.GTToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_LEQ_توكين` | `simplesat.constraints.parser.LEQToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_LT_توكين` | `simplesat.constraints.parser.LTToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_أي_توكين` | `simplesat.constraints.parser.AnyToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_توكين` | `simplesat.constraints.parser.Token` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_ديستريبوتيون_اسم_توكين` | `simplesat.constraints.parser.DistributionNameToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_فاصلة_توكين` | `simplesat.constraints.parser.CommaToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_فيرسيون_توكين` | `simplesat.constraints.parser.VersionToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_كومباريسون_توكين` | `simplesat.constraints.parser.ComparisonToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_نوت_توكين` | `simplesat.constraints.parser.NotToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_يكوال_توكين` | `simplesat.constraints.parser.EqualToken` | دالة |
| `سيمبليسات_كونسترينتس_بارسير_ينبكج_وبستريم_طابق_توكين` | `simplesat.constraints.parser.EnpkgUpstreamMatchToken` | دالة |
| `سيمبليسات_كونسترينتس_باكاج_بارسير_باكاج_إلى_بريتي_نص` | `simplesat.constraints.package_parser.package_to_pretty_string` | دالة |
| `سيمبليسات_كونسترينتس_باكاج_بارسير_بريتي_باكاج_نص_بارسير` | `simplesat.constraints.package_parser.PrettyPackageStringParser` | دالة |
| `سيمبليسات_كونسترينتس_باكاج_بارسير_بريتي_باكاج_نص_بارسير_بارس` | `simplesat.constraints.package_parser.PrettyPackageStringParser.parse` | دالة |
| `سيمبليسات_كونسترينتس_باكاج_بارسير_بريتي_باكاج_نص_بارسير_بارس_إلى_باكاج` | `simplesat.constraints.package_parser.PrettyPackageStringParser.parse_to_package` | دالة |
| `سيمبليسات_كونسترينتس_باكاج_بارسير_كونسترينتس_إلى_بريتي_سترينجس` | `simplesat.constraints.package_parser.constraints_to_pretty_strings` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_بارس_باكاج_فول_اسم` | `simplesat.constraints.requirement.parse_package_full_name` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت` | `simplesat.constraints.requirement.Requirement` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_إلى_كونسترينتس` | `simplesat.constraints.requirement.Requirement.to_constraints` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_فروم_باكاج_نص` | `simplesat.constraints.requirement.Requirement.from_package_string` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_فروم_كونسترينتس` | `simplesat.constraints.requirement.Requirement.from_constraints` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_ريكويريمينت_مطابقات` | `simplesat.constraints.requirement.Requirement.matches` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_كونفليكت_ريكويريمينت` | `simplesat.constraints.requirement.ConflictRequirement` | دالة |
| `سيمبليسات_كونسترينتس_ريكويريمينت_ينستال_ريكويريمينت` | `simplesat.constraints.requirement.InstallRequirement` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_LEQ_LEAST_UPPER_BOUND` | `simplesat.constraints.constraint_modifiers.LEQ_LEAST_UPPER_BOUND` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_أي` | `simplesat.constraints.constraint_modifiers.Any_` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_اس_ضبط` | `simplesat.constraints.constraint_modifiers.as_set` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس` | `simplesat.constraints.constraint_modifiers.ConstraintModifiers` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس_احذف` | `simplesat.constraints.constraint_modifiers.ConstraintModifiers.remove` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس_اسديكت` | `simplesat.constraints.constraint_modifiers.ConstraintModifiers.asdict` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_كونسترينت_موديفيرس_حدّث` | `simplesat.constraints.constraint_modifiers.ConstraintModifiers.update` | دالة |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_موديفي_ريكويريمينت` | `simplesat.constraints.constraint_modifiers.modify_requirement` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_GEQ` | `simplesat.constraints.kinds.GEQ` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_GEQ_مطابقات` | `simplesat.constraints.kinds.GEQ.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_GT` | `simplesat.constraints.kinds.GT` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_GT_مطابقات` | `simplesat.constraints.kinds.GT.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_I_فيرسيون_كونسترينت` | `simplesat.constraints.kinds.IVersionConstraint` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_I_كونسترينت` | `simplesat.constraints.kinds.IConstraint` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_I_كونسترينت_مطابقات` | `simplesat.constraints.kinds.IConstraint.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_LEQ` | `simplesat.constraints.kinds.LEQ` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_LEQ_مطابقات` | `simplesat.constraints.kinds.LEQ.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_LT` | `simplesat.constraints.kinds.LT` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_LT_مطابقات` | `simplesat.constraints.kinds.LT.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_أي` | `simplesat.constraints.kinds.Any` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_أي_مطابقات` | `simplesat.constraints.kinds.Any.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_نوت` | `simplesat.constraints.kinds.Not` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_نوت_مطابقات` | `simplesat.constraints.kinds.Not.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_يكوال` | `simplesat.constraints.kinds.Equal` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_يكوال_مطابقات` | `simplesat.constraints.kinds.Equal.matches` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_ينبكج_وبستريم_طابق` | `simplesat.constraints.kinds.EnpkgUpstreamMatch` | دالة |
| `سيمبليسات_كونسترينتس_كيندس_ينبكج_وبستريم_طابق_مطابقات` | `simplesat.constraints.kinds.EnpkgUpstreamMatch.matches` | دالة |
| `سيمبليسات_كونسترينتس_مولتي_مولتي_كونسترينتس` | `simplesat.constraints.multi.MultiConstraints` | دالة |
| `سيمبليسات_كونسترينتس_مولتي_مولتي_كونسترينتس_مطابقات` | `simplesat.constraints.multi.MultiConstraints.matches` | دالة |
| `سيمبليسات_وتيلس_جراف_باكاج_ليت_ديبيندينسي_جراف` | `simplesat.utils.graph.package_lit_dependency_graph` | دالة |
| `سيمبليسات_وتيلس_جراف_باكتراك` | `simplesat.utils.graph.backtrack` | دالة |
| `سيمبليسات_وتيلس_جراف_بريدث_أول_سيرتش` | `simplesat.utils.graph.breadth_first_search` | دالة |
| `سيمبليسات_وتيلس_جراف_ترانسيتيف_نيغبورس` | `simplesat.utils.graph.transitive_neighbors` | دالة |
| `سيمبليسات_وتيلس_جراف_توبوسورت` | `simplesat.utils.graph.toposort` | دالة |
| `سيمبليسات_وتيلس_جراف_كونيكتيد_نوديس` | `simplesat.utils.graph.connected_nodes` | دالة |
| `سيمبليسات_وتيلس_مكدتيمب` | `simplesat.utils.mkdtemp` | دالة |
| `سيمبليسات_يرورس_ساتيسفيابيليتي_خطأ` | `simplesat.errors.SatisfiabilityError` | دالة |
| `سيمبليسات_يرورس_ساتيسفيابيليتي_خطأ_ويث_هينت` | `simplesat.errors.SatisfiabilityErrorWithHint` | دالة |
| `سيمبليسات_يرورس_سولفير_استثناء` | `simplesat.errors.SolverException` | دالة |
| `سيمبليسات_يرورس_ميسينج_كونفليكتس` | `simplesat.errors.MissingConflicts` | دالة |
| `سيمبليسات_يرورس_ميسينج_ينستال_ريكويريس` | `simplesat.errors.MissingInstallRequires` | دالة |
| `سيمبليسات_يرورس_نو_باكاج_فاوند` | `simplesat.errors.NoPackageFound` | دالة |
| `سيمبليسات_يرورس_ونيكسبيكتيدلي_ساتيسفيابل` | `simplesat.errors.UnexpectedlySatisfiable` | دالة |
| `سيمبليسات_يرورس_ينفاليد_ديبيندينسي_نص` | `simplesat.errors.InvalidDependencyString` | دالة |
| `سيمبليسات_يرورس_ينفاليد_كونسترينت` | `simplesat.errors.InvalidConstraint` | دالة |
| `سيمبليسات_يكسامبليس_فان_دير_وايردين_فان_دير_وايردين` | `simplesat.examples.van_der_waerden.van_der_waerden` | دالة |
| `سيمبليسات_تيست_بيانات_HERE` | `simplesat.test_data.HERE` | ثابت |
| `سيمبليسات_تيست_بيانات_NUMPY_INDEX` | `simplesat.test_data.NUMPY_INDEX` | ثابت |
| `سيمبليسات_تيست_بيانات_ينديسيس_DIR` | `simplesat.test_data.INDICES_DIR` | ثابت |
| `سيمبليسات_تيست_وتيلس_HERE` | `simplesat.test_utils.HERE` | ثابت |
| `سيمبليسات_روليس_جينيراتور_يندينت` | `simplesat.rules_generator.INDENT` | ثابت |
| `سيمبليسات_كونسترينتس_كونسترينت_موديفيرس_MAX_BUILD` | `simplesat.constraints.constraint_modifiers.MAX_BUILD` | ثابت |
