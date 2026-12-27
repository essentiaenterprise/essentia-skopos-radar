![Essentia Skopos Radar](assets/banner.svg)

# EΣΣΞNTIλ Skopos Radar ∞

**Discover new AI tools before they go mainstream.**  
**اكتشف أدوات الذكاء الاصطناعي قبل انتشارها.**

Essentia Skopos Radar scans GitHub every day for newly created artificial-intelligence repositories, classifies them, scores their discovery signal, flags trust risks, and publishes a bilingual Arabic–English report. It is free, open source, and runs entirely on GitHub Actions.

يرصد Essentia Skopos Radar يومياً مستودعات الذكاء الاصطناعي الجديدة على GitHub، ويصنفها، ويمنحها درجة اكتشاف، وينبه إلى مخاطر الثقة، وينشر تقريراً بالعربية والإنجليزية. المشروع مجاني ومفتوح المصدر ويعمل بالكامل على GitHub Actions.

## Latest report | أحدث تقرير

![Daily report preview](assets/report-preview.svg)

- [Daily report | التقرير اليومي](reports/latest.md)
- [Machine-readable data | البيانات](data/latest.json)
- [Methodology | المنهجية](docs/methodology.md)

## Categories | الفئات

AI Agents · Models & Training · Creative & Media · Developer Tools · Learning & Knowledge  
وكلاء الذكاء الاصطناعي · النماذج والتدريب · الإبداع والوسائط · أدوات المطورين · التعلم والمعرفة

## Score | الدرجة

The Radar Score /100 combines stars, growth velocity, license clarity, and description quality. Flags highlight unverified licenses and unusually fast growth. A score is a discovery signal, not a safety guarantee.

تجمع درجة الرادار النجوم وسرعة النمو ووضوح الرخصة وجودة الوصف. التنبيهات تبرز الرخص غير المؤكدة والنمو السريع. الدرجة مؤشر اكتشاف وليست ضمان أمان.

## Run locally | التشغيل محلياً

```bash
PYTHONPATH=src python -m skopos
python -m unittest discover -s tests -v
```

No dependencies. Python 3.10+.  
بدون مكتبات خارجية. بايثون 3.10 أو أحدث.

## Daily automation | الأتمتة اليومية

GitHub Actions runs the radar daily at 05:17 UTC and commits the refreshed bilingual report.

يعمل GitHub Actions يومياً الساعة 05:17 UTC وينشر التقرير المحدث باللغتين.

## Publisher | الناشر

Essentia Enterprise — https://essentiaenterprise.github.io/

## License | الرخصة

MIT
