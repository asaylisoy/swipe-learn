import json,pathlib,re,sys
d=pathlib.Path(sys.argv[1])
cards="\n".join((d/"content"/f"{n}.txt").read_text() for n in ["job","alt","code","arch","cyber","quiz","sflquiz"])
# Tez bölümü JSON'dan gelir: frage -> başlık, antwort -> A, merksatz -> SAY, typ -> TAG
# tez = eski plan, tez2 = güncel plan (Gespräch 03.12.2026)
for sec,fn in (("tez2","tez2.json"),("tez","tez.json")):
    for c in json.loads((d/"content"/fn).read_text())["karten"]:
        assert "|" not in c["frage"] and "\n" not in c["antwort"]+c.get("merksatz",""), c["id"]
        cards+=f"\n@@ {sec} | {c['kategorie']} | {c['frage']}\nTAG: {c['typ']}\nA: {c['antwort']}\n"+(f"SAY: {c['merksatz']}\n" if c.get("merksatz") else "")
# SFL dersi doğrudan sfl_karteikarten.md'den gelir: "# bölüm" / "### alt başlık" -> konu, **Qn:** -> başlık, **An:** -> A
md=(d/"sfl_karteikarten.md").read_text()
cards+="""
@@ sfl | 00 Start | 🔐 Bu bölüm nasıl kullanılır?
A: SFL dersinin (Sicherheit: Fragen und Lösungsansätze) bütün soru-cevapları, ders sırasıyla.
- **Konu menüsü:** Bir bölümün tamamını (ör. “02 Symmetric Cryptography”) ya da tek bir alt başlığı seç.
- **📇 Kart modu:** Önce cevabı kendin söyle, sonra aç. Bilemediklerine “↻ Tekrar” de; 1, 3 ve 7 gün sonra tekrar gelir.
- `[+]` = slaytta yazmıyor, sonradan eklenen açıklama ya da düzeltme.
- `⊕` = XOR, `|` = art arda ekleme (concatenation).
- **📝 Rastgele test:** Üstteki sarı butondan; tüm dersten ya da tek bölümden çoktan seçmeli sorular.
- Karttaki Q numarası, not dosyasındaki soru numarasıdır.
"""
ch=sub=q=None; n=0
for ln in md.splitlines():
    if m:=re.match(r"# (\d\d .+)$",ln): ch,sub=m[1],None
    elif m:=re.match(r"### (.+)$",ln): sub=m[1]
    elif m:=re.match(r"\*\*Q(\d+):\*\* (.+)$",ln): assert q is None and "|" not in m[2],ln; q=m
    elif m:=re.match(r"\*\*A(\d+):\*\* (.+)$",ln):
        assert q and q[1]==m[1],ln
        cards+=f"\n@@ sfl | {ch}{' · '+sub if sub else ''} | {q[2]}\nTAG: Q{q[1]}\nA: {m[2]}\n"; q=None; n+=1
assert q is None and n==len(re.findall(r"^\*\*Q\d+:",md,re.M)),"SFL: eksik soru/cevap"
# </script> metni sayfayı kırar; burada <\/script yazılır, template parse() geri çevirir
cards=re.sub(r"</(script)",r"<\\/\1",cards,flags=re.I)
assert "</script" not in cards.lower() and "<!--" not in cards
(d/"index.html").write_text((d/"template.html").read_text().replace("%%CARDS%%",cards))
