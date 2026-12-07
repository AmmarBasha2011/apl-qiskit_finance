"""مولّد تلقائياً — مكتبة qiskit_finance لـ APL.

مكتبة qiskit_finance للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qiskit_finance، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QISKIT_FINANCE_FUNCS = {
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_ديفيرسيفيكاتيون_بورتفوليو_ديفيرسيفيكاتيون": "qiskit_finance.applications.optimization.portfolio_diversification.PortfolioDiversification",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_ديفيرسيفيكاتيون_بورتفوليو_ديفيرسيفيكاتيون_إلى_كوادراتيك_بروجرام": "qiskit_finance.applications.optimization.portfolio_diversification.PortfolioDiversification.to_quadratic_program",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_ديفيرسيفيكاتيون_بورتفوليو_ديفيرسيفيكاتيون_ينتيربريت": "qiskit_finance.applications.optimization.portfolio_diversification.PortfolioDiversification.interpret",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون": "qiskit_finance.applications.optimization.portfolio_optimization.PortfolioOptimization",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_إلى_كوادراتيك_بروجرام": "qiskit_finance.applications.optimization.portfolio_optimization.PortfolioOptimization.to_quadratic_program",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_فاريانك": "qiskit_finance.applications.optimization.portfolio_optimization.PortfolioOptimization.portfolio_variance",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_يكسبيكتيد_قيمة": "qiskit_finance.applications.optimization.portfolio_optimization.PortfolioOptimization.portfolio_expected_value",
    "قيسكيت_فينانك_ابليكاتيونس_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_بورتفوليو_وبتيميزاتيون_ينتيربريت": "qiskit_finance.applications.optimization.portfolio_optimization.PortfolioOptimization.interpret",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_ثابت_ينكوم_بريسينج_ثابت_ينكوم_بريسينج": "qiskit_finance.applications.estimation.fixed_income_pricing.FixedIncomePricing",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_ثابت_ينكوم_بريسينج_ثابت_ينكوم_بريسينج_إلى_يستيماتيون_بروبليم": "qiskit_finance.applications.estimation.fixed_income_pricing.FixedIncomePricing.to_estimation_problem",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_ثابت_ينكوم_بريسينج_ثابت_ينكوم_بريسينج_ينتيربريت": "qiskit_finance.applications.estimation.fixed_income_pricing.FixedIncomePricing.interpret",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يستيماتيون_ابليكاتيون_يستيماتيون_ابليكاتيون": "qiskit_finance.applications.estimation.estimation_application.EstimationApplication",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يستيماتيون_ابليكاتيون_يستيماتيون_ابليكاتيون_إلى_يستيماتيون_بروبليم": "qiskit_finance.applications.estimation.estimation_application.EstimationApplication.to_estimation_problem",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يستيماتيون_ابليكاتيون_يستيماتيون_ابليكاتيون_ينتيربريت": "qiskit_finance.applications.estimation.estimation_application.EstimationApplication.interpret",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يوروبين_استدعاء_بريسينج_يوروبين_استدعاء_بريسينج": "qiskit_finance.applications.estimation.european_call_pricing.EuropeanCallPricing",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يوروبين_استدعاء_بريسينج_يوروبين_استدعاء_بريسينج_إلى_يستيماتيون_بروبليم": "qiskit_finance.applications.estimation.european_call_pricing.EuropeanCallPricing.to_estimation_problem",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يوروبين_استدعاء_بريسينج_يوروبين_استدعاء_بريسينج_ينتيربريت": "qiskit_finance.applications.estimation.european_call_pricing.EuropeanCallPricing.interpret",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يوروبين_استدعاء_فرق_يوروبين_استدعاء_فرق": "qiskit_finance.applications.estimation.european_call_delta.EuropeanCallDelta",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يوروبين_استدعاء_فرق_يوروبين_استدعاء_فرق_إلى_يستيماتيون_بروبليم": "qiskit_finance.applications.estimation.european_call_delta.EuropeanCallDelta.to_estimation_problem",
    "قيسكيت_فينانك_ابليكاتيونس_يستيماتيون_يوروبين_استدعاء_فرق_يوروبين_استدعاء_فرق_ينتيربريت": "qiskit_finance.applications.estimation.european_call_delta.EuropeanCallDelta.interpret",
    "قيسكيت_فينانك_بيانات_بروفيديرس_بيانات_عند_ديماند_بروفيدير_بيانات_عند_ديماند_بروفيدير": "qiskit_finance.data_providers.data_on_demand_provider.DataOnDemandProvider",
    "قيسكيت_فينانك_بيانات_بروفيديرس_بيانات_عند_ديماند_بروفيدير_بيانات_عند_ديماند_بروفيدير_شغّل": "qiskit_finance.data_providers.data_on_demand_provider.DataOnDemandProvider.run",
    "قيسكيت_فينانك_بيانات_بروفيديرس_عشوائي_بيانات_بروفيدير_عشوائي_بيانات_بروفيدير": "qiskit_finance.data_providers.random_data_provider.RandomDataProvider",
    "قيسكيت_فينانك_بيانات_بروفيديرس_عشوائي_بيانات_بروفيدير_عشوائي_بيانات_بروفيدير_شغّل": "qiskit_finance.data_providers.random_data_provider.RandomDataProvider.run",
    "قيسكيت_فينانك_بيانات_بروفيديرس_ويكيبيديا_بيانات_بروفيدير_ويكيبيديا_بيانات_بروفيدير": "qiskit_finance.data_providers.wikipedia_data_provider.WikipediaDataProvider",
    "قيسكيت_فينانك_بيانات_بروفيديرس_ويكيبيديا_بيانات_بروفيدير_ويكيبيديا_بيانات_بروفيدير_شغّل": "qiskit_finance.data_providers.wikipedia_data_provider.WikipediaDataProvider.run",
    "قيسكيت_فينانك_بيانات_بروفيديرس_ياهو_بيانات_بروفيدير_ياهو_بيانات_بروفيدير": "qiskit_finance.data_providers.yahoo_data_provider.YahooDataProvider",
    "قيسكيت_فينانك_بيانات_بروفيديرس_ياهو_بيانات_بروفيدير_ياهو_بيانات_بروفيدير_شغّل": "qiskit_finance.data_providers.yahoo_data_provider.YahooDataProvider.run",
    "قيسكيت_فينانك_بيانات_بروفيديرس_يكستشانج_بيانات_بروفيدير_يكستشانج_بيانات_بروفيدير": "qiskit_finance.data_providers.exchange_data_provider.ExchangeDataProvider",
    "قيسكيت_فينانك_بيانات_بروفيديرس_يكستشانج_بيانات_بروفيدير_يكستشانج_بيانات_بروفيدير_شغّل": "qiskit_finance.data_providers.exchange_data_provider.ExchangeDataProvider.run",
    "قيسكيت_فينانك_سيركويت_ليبراري_بروبابيليتي_ديستريبوتيونس_جاوسيان_كونديتيونال_ينديبيندينك_موديل_جاوسيان_كونديتيونال_ينديبيندينك_موديل": "qiskit_finance.circuit.library.probability_distributions.gaussian_conditional_independence_model.GaussianConditionalIndependenceModel",
    "قيسكيت_فينانك_سيركويت_ليبراري_بروبابيليتي_ديستريبوتيونس_لوجنورمال_سجل_نورمال_ديستريبوتيون": "qiskit_finance.circuit.library.probability_distributions.lognormal.LogNormalDistribution",
    "قيسكيت_فينانك_سيركويت_ليبراري_بروبابيليتي_ديستريبوتيونس_نورمال_نورمال_ديستريبوتيون": "qiskit_finance.circuit.library.probability_distributions.normal.NormalDistribution",
    "قيسكيت_فينانك_سيركويت_ليبراري_بروبابيليتي_ديستريبوتيونس_ونيفورم_ونيفورم_ديستريبوتيون": "qiskit_finance.circuit.library.probability_distributions.uniform.UniformDistribution",
    "قيسكيت_فينانك_سيركويت_ليبراري_بيوف_فونكتيونس_ثابت_ينكوم_بريسينج_وبجيكتيف_ثابت_ينكوم_بريسينج_وبجيكتيف": "qiskit_finance.circuit.library.payoff_functions.fixed_income_pricing_objective.FixedIncomePricingObjective",
    "قيسكيت_فينانك_سيركويت_ليبراري_بيوف_فونكتيونس_ثابت_ينكوم_بريسينج_وبجيكتيف_ثابت_ينكوم_بريسينج_وبجيكتيف_بوست_بروسيسينج": "qiskit_finance.circuit.library.payoff_functions.fixed_income_pricing_objective.FixedIncomePricingObjective.post_processing",
    "قيسكيت_فينانك_سيركويت_ليبراري_بيوف_فونكتيونس_يوروبين_استدعاء_بريسينج_وبجيكتيف_يوروبين_استدعاء_بريسينج_وبجيكتيف": "qiskit_finance.circuit.library.payoff_functions.european_call_pricing_objective.EuropeanCallPricingObjective",
    "قيسكيت_فينانك_سيركويت_ليبراري_بيوف_فونكتيونس_يوروبين_استدعاء_بريسينج_وبجيكتيف_يوروبين_استدعاء_بريسينج_وبجيكتيف_بوست_بروسيسينج": "qiskit_finance.circuit.library.payoff_functions.european_call_pricing_objective.EuropeanCallPricingObjective.post_processing",
    "قيسكيت_فينانك_سيركويت_ليبراري_بيوف_فونكتيونس_يوروبين_استدعاء_فرق_وبجيكتيف_يوروبين_استدعاء_فرق_وبجيكتيف": "qiskit_finance.circuit.library.payoff_functions.european_call_delta_objective.EuropeanCallDeltaObjective",
    "قيسكيت_فينانك_سيركويت_ليبراري_بيوف_فونكتيونس_يوروبين_استدعاء_فرق_وبجيكتيف_يوروبين_استدعاء_فرق_وبجيكتيف_بوست_بروسيسينج": "qiskit_finance.circuit.library.payoff_functions.european_call_delta_objective.EuropeanCallDeltaObjective.post_processing",
    "قيسكيت_فينانك_فيرسيون_جلب_فيرسيون_معلومات": "qiskit_finance.version.get_version_info",
    "قيسكيت_فينانك_فيرسيون_جيت_فيرسيون": "qiskit_finance.version.git_version",
    "قيسكيت_فينانك_يكسيبتيونس_قيسكيت_فينانك_خطأ": "qiskit_finance.exceptions.QiskitFinanceError",
}

QISKIT_FINANCE_CONSTS = {
    "قيسكيت_فينانك_فيرسيون_ROOT_DIR": "qiskit_finance.version.ROOT_DIR",
    "قيسكيت_فينانك_فيرسيون_فيرسيون": "qiskit_finance.version.VERSION",
    "قيسكيت_فينانك_فيرسيون_قيسكيت_DIR": "qiskit_finance.version.QISKIT_DIR",
}

IMPORT_MODULES = ['qiskit_finance', 'qiskit_finance.applications.estimation.estimation_application', 'qiskit_finance.applications.estimation.european_call_delta', 'qiskit_finance.applications.estimation.european_call_pricing', 'qiskit_finance.applications.estimation.fixed_income_pricing', 'qiskit_finance.applications.optimization.portfolio_diversification', 'qiskit_finance.applications.optimization.portfolio_optimization', 'qiskit_finance.circuit.library.payoff_functions.european_call_delta_objective', 'qiskit_finance.circuit.library.payoff_functions.european_call_pricing_objective', 'qiskit_finance.circuit.library.payoff_functions.fixed_income_pricing_objective', 'qiskit_finance.circuit.library.probability_distributions.gaussian_conditional_independence_model', 'qiskit_finance.circuit.library.probability_distributions.lognormal', 'qiskit_finance.circuit.library.probability_distributions.normal', 'qiskit_finance.circuit.library.probability_distributions.uniform', 'qiskit_finance.data_providers.data_on_demand_provider', 'qiskit_finance.data_providers.exchange_data_provider', 'qiskit_finance.data_providers.random_data_provider', 'qiskit_finance.data_providers.wikipedia_data_provider', 'qiskit_finance.data_providers.yahoo_data_provider', 'qiskit_finance.exceptions', 'qiskit_finance.version']
IMPORT_CHECK = r"(?<![\w.])(?:qiskit_finance)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QISKIT_FINANCE_HELP = [
    "# qiskit_finance - مكتبة qiskit_finance للغة APL",
]

_QISKIT_FINANCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qiskit_finance_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QISKIT_FINANCE_CONSTS:
        return QISKIT_FINANCE_CONSTS[word]
    if word in QISKIT_FINANCE_FUNCS:
        return QISKIT_FINANCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QISKIT_FINANCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QISKIT_FINANCE_TOKEN.sub(_qiskit_finance_replace, text)
