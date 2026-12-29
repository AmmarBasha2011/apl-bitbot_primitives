Last updated: 2026-12-08

# مكتبة bitbot_primitives للغة APL

مكتبة agentkit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentkit`.

## التثبيت

```
عمار مكتبة تحميل bitbot_primitives
```

أو من داخل مشروعك:

```apl
استورد agentkit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentkit`، فلازم تكون متسطبة:

```
pip install bitbot-primitives
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 45، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير` | `agentkit.outcomes.OutcomeTracker` | دالة |
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير_إحصاءات` | `agentkit.outcomes.OutcomeTracker.stats` | دالة |
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير_إحصاءات_حسب_شرط` | `agentkit.outcomes.OutcomeTracker.stats_by_condition` | دالة |
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير_جلب_بيندينج` | `agentkit.outcomes.OutcomeTracker.get_pending` | دالة |
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير_جلب_ريسينت` | `agentkit.outcomes.OutcomeTracker.get_recent` | دالة |
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير_ريكورد_اوتكوم` | `agentkit.outcomes.OutcomeTracker.record_outcome` | دالة |
| `اجينتكيت_اوتكوميس_اوتكوم_تراكير_ريكورد_ديسيسيون` | `agentkit.outcomes.OutcomeTracker.record_decision` | دالة |
| `اجينتكيت_بليبوك_بليبوك` | `agentkit.playbook.Playbook` | دالة |
| `اجينتكيت_بليبوك_بليبوك_أضف_رول` | `agentkit.playbook.Playbook.add_rule` | دالة |
| `اجينتكيت_بليبوك_بليبوك_إحصاءات` | `agentkit.playbook.Playbook.stats` | دالة |
| `اجينتكيت_بليبوك_بليبوك_إلى_برومبت_بلوك` | `agentkit.playbook.Playbook.to_prompt_block` | دالة |
| `اجينتكيت_بليبوك_بليبوك_جلب_اكتيف` | `agentkit.playbook.Playbook.get_active` | دالة |
| `اجينتكيت_بليبوك_بليبوك_جلب_رول` | `agentkit.playbook.Playbook.get_rule` | دالة |
| `اجينتكيت_بليبوك_بليبوك_ريجيستير_يفالواتور` | `agentkit.playbook.Playbook.register_evaluator` | دالة |
| `اجينتكيت_بليبوك_بليبوك_كونفيرم_رول` | `agentkit.playbook.Playbook.confirm_rule` | دالة |
| `اجينتكيت_بليبوك_بليبوك_يفالوات` | `agentkit.playbook.Playbook.evaluate` | دالة |
| `اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي` | `agentkit.reflexivity.Reflexivity` | دالة |
| `اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_إحصاءات` | `agentkit.reflexivity.Reflexivity.stats` | دالة |
| `اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_إلى_برومبت_بلوك` | `agentkit.reflexivity.Reflexivity.to_prompt_block` | دالة |
| `اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_حدّث` | `agentkit.reflexivity.Reflexivity.update` | دالة |
| `اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_شاولد_بلوك_بوي` | `agentkit.reflexivity.Reflexivity.should_block_buy` | دالة |
| `اجينتكيت_ريفليكسيفيتي_ريفليكسيفيتي_شاولد_بلوك_سيل` | `agentkit.reflexivity.Reflexivity.should_block_sell` | دالة |
| `اجينتكيت_سيركويت_سيركويت_بريكير` | `agentkit.circuit.CircuitBreaker` | دالة |
| `اجينتكيت_سيركويت_سيركويت_بريكير_إحصاءات` | `agentkit.circuit.CircuitBreaker.stats` | دالة |
| `اجينتكيت_سيركويت_سيركويت_بريكير_تشيك` | `agentkit.circuit.CircuitBreaker.check` | دالة |
| `اجينتكيت_سيركويت_سيركويت_بريكير_فورك_ريسيت` | `agentkit.circuit.CircuitBreaker.force_reset` | دالة |
| `اجينتكيت_كونتراديكتيون_كونتراديكتيون_ديتيكتور` | `agentkit.contradiction.ContradictionDetector` | دالة |
| `اجينتكيت_كونتراديكتيون_كونتراديكتيون_ديتيكتور_أضف_رول` | `agentkit.contradiction.ContradictionDetector.add_rule` | دالة |
| `اجينتكيت_كونتراديكتيون_كونتراديكتيون_ديتيكتور_اناليز` | `agentkit.contradiction.ContradictionDetector.analyze` | دالة |
| `اجينتكيت_ليسونس_ليسونس_ميموري` | `agentkit.lessons.LessonsMemory` | دالة |
| `اجينتكيت_ليسونس_ليسونس_ميموري_إحصاءات` | `agentkit.lessons.LessonsMemory.stats` | دالة |
| `اجينتكيت_ليسونس_ليسونس_ميموري_إلى_برومبت_بلوك` | `agentkit.lessons.LessonsMemory.to_prompt_block` | دالة |
| `اجينتكيت_ليسونس_ليسونس_ميموري_جلب_توب` | `agentkit.lessons.LessonsMemory.get_top` | دالة |
| `اجينتكيت_ليسونس_ليسونس_ميموري_ريكورد` | `agentkit.lessons.LessonsMemory.record` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس` | `agentkit.metrics.SelfMetrics` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس_إحصاءات` | `agentkit.metrics.SelfMetrics.stats` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس_إلى_برومبت_بلوك` | `agentkit.metrics.SelfMetrics.to_prompt_block` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس_جلب_شرط_إحصاءات` | `agentkit.metrics.SelfMetrics.get_condition_stats` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس_ريبورت` | `agentkit.metrics.SelfMetrics.report` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس_ريكورد_اكتيون` | `agentkit.metrics.SelfMetrics.record_action` | دالة |
| `اجينتكيت_ميتريكس_سيلف_ميتريكس_ريكورد_اوتكوم` | `agentkit.metrics.SelfMetrics.record_outcome` | دالة |
| `اجينتكيت_هوميليتي_يبيستيميك_هوميليتي` | `agentkit.humility.EpistemicHumility` | دالة |
| `اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_إحصاءات` | `agentkit.humility.EpistemicHumility.stats` | دالة |
| `اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_اسيس` | `agentkit.humility.EpistemicHumility.assess` | دالة |
| `اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_ريكورد` | `agentkit.humility.EpistemicHumility.record` | دالة |
| `اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_KNOWN_ثريشولد` | `agentkit.humility.EpistemicHumility.KNOWN_THRESHOLD` | ثابت |
| `اجينتكيت_هوميليتي_يبيستيميك_هوميليتي_RARE_ثريشولد` | `agentkit.humility.EpistemicHumility.RARE_THRESHOLD` | ثابت |
