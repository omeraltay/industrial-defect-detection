# Industrial defect detection
**Synthetic baseline · Python 3.10+** | [Türkçe](#türkçe)

Run `python3 demo.py` and `python3 -m unittest -v`. No dependencies or image downloads.

The detector flags pixels more than 20 intensity units darker than the image median. The demo compares two illumination levels, with and without a 3 × 4 dark patch. Output columns are illumination, patch present and flagged pixel count.

The test checks exact pixel coordinates over ten noise seeds at each light level. A second test demonstrates a limitation: a shadow across one row triggers 32 false positives. No model has been trained.

### Next experiment
Split real samples by production batch before training. Keep the test batches untouched during threshold selection. Compare the baseline with a learned model using missed defective parts, false rejects per 1,000 good parts and pixel overlap where masks exist.

### Türkçe
Bu başlangıç deneyi sentetik gri görüntülerde medyandan 20 birimden fazla koyu pikselleri bulur. İki aydınlatma seviyesinde 12 piksellik kusur aranır. Gölge deneyi 32 yanlış pozitif üretir. Henüz model eğitilmedi. Gerçek ürünlerde başarı ölçümü için üretim partilerine göre ayrılmış veri gerekir.
