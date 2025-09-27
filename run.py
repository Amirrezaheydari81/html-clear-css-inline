from bs4 import BeautifulSoup

# ورودی HTML نمونه (میتونی از فایل هم بخونی)
html = """
<html>
  <head><title>مثال</title></head>
  <body>
    <div class="container main">
      <h1 class="title">سلام دنیا</h1>
      <p class="text muted">این یک متن آزمایشی است.</p>
      <a href="#" class="btn btn-primary">کلیک کن</a>
    </div>
  </body>
</html>
"""

# پارس کردن HTML
soup = BeautifulSoup(html, "html.parser")

# حذف کردن کلاس‌ها
for tag in soup.find_all(True):
    if "class" in tag.attrs:
        del tag.attrs["class"]

# ذخیره کردن خروجی در فایل
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(soup.prettify())

print("✅ خروجی در فایل output.txt ذخیره شد")
