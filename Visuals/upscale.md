# تكبير الصور بـ Real-ESRGAN

المستودع: https://github.com/xinntao/Real-ESRGAN (ترخيص BSD-3-Clause)

## الخطوات
١. نزّل المستودع:
```
git clone https://github.com/xinntao/Real-ESRGAN.git
cd Real-ESRGAN
pip install basicsr facexlib gfpgan
pip install -r requirements.txt
python setup.py develop
```
٢. نزّل الموديل (من صفحة Releases في نفس المستودع) وحطه في مجلد `weights`.
٣. شغّل التكبير على مجلد صور:
```
python inference_realesrgan.py -n RealESRGAN_x4plus -i inputs -o results
```
الصور الناتجة في مجلد `results` بأربع أضعاف المقاس.

## امتى تستخدمه
- صورة طلعت صغيرة من توليد أو من سكرين شوت وحابب تستخدمها في فيديو 1080p.
- مش بيصلّح صورة مشوشة أوي، بيكبّرها وينضّفها بس.

## بديل أخف
لو التثبيت تقيل على الجهاز، كبّر بمقاس أكبر من الأول في أداة التوليد نفسها، أو استخدم `ffmpeg -vf scale` (تكبير بس بدون تحسين جودة).
