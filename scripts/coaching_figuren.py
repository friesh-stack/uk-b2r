"""Erzeugt coaching/romanfiguren (Seite und PDF) und die Übersicht coaching/index.html. Text: Claudia-Maria Schneider.
Aufruf: python3 scripts/coaching_figuren.py   (braucht segno und playwright für das PDF)"""
import os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import coaching_text as C
from coaching_text import e,foto,pfoto
Z=os.path.join(C.B,"coaching/romanfiguren");URL="https://eu-b2r.com/coaching/romanfiguren/"
C.FOTO.update({"f_start":("1752137666154-34d38ba92dd7","a-typewriter-notepad-and-crumpled-paper-are-shown-jmzMDRiuQfM","Ajay Deewan","Schreibmaschine, Notizblock und zerknülltes Papier auf einem dunklen Tisch","Wer wird hier gleich lebendig?"),
"f_bogen":("1599083644257-e48867dae83b","silhouette-of-woman-standing-near-window-JrMxdyAlFDw","okeykat","Schatten einer Frau vor orange leuchtenden Fenstern","Erst nur ein Umriss, dann ein Mensch."),
"f_koffer":("1494274782939-268883e8903f","7kNcci1MrsE","Clem Onojeghuo","Hand in Tweedjacke trägt einen alten Lederkoffer","Was trägt deine Figur mit sich herum?"),
"f_interview":("1554624219-53b6cfa2c0a6","2faXb4tezos","CHUTTERSNAP","Zwei leere Sessel mit einer Lampe dazwischen","Nimm Platz und frag sie aus."),
"f_gegner":("1745510618982-79ee6f401799","two-chess-knights-face-each-other-on-the-board-6hwlMYt1Otk","Arturo Añez","Ein weißer und ein schwarzer Springer stehen sich auf dem Schachbrett gegenüber","Zwei Gegner, die sich ähnlicher sind, als ihnen lieb ist.")})
fett=lambda s:re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",e(s))
INTRO=["Wenn man einen längeren Text schreiben möchte – beispielsweise einen Roman –, lohnt es sich, den Hauptfiguren besondere Aufmerksamkeit zu schenken. Schließlich tragen sie die Geschichte, treiben die Handlung voran und sorgen dafür, dass die Leserinnen und Leser emotional am Geschehen teilnehmen. Besonders wichtig ist dabei das Zusammenspiel zwischen Protagonistin und Antagonist: Was treibt die beiden an? Welche Wünsche, Ängste und Geheimnisse haben sie? Und was verbindet oder trennt sie?",
"Eine gute Möglichkeit, sich den eigenen Figuren anzunähern, ist das Anlegen eines **Charakterbogens**. Darin sammelt man alle wichtigen Informationen über eine Figur: ihr Aussehen, ihre Herkunft, ihre Lebensumstände, ihre Vorlieben und Abneigungen, ihre Stärken und Schwächen. Aber auch ihre Träume, Ängste, Überzeugungen und inneren Konflikte sollten darin ihren Platz finden.",
"Dabei geht es nicht darum, möglichst viele Informationen zusammenzutragen. Vielmehr soll der Charakterbogen helfen, die Figur in ihrer Gesamtheit zu verstehen. Was macht sie glücklich? Was bringt sie auf die Palme? Wie verhält sie sich, wenn sie unter Druck gerät? Was würde sie niemals tun – und unter welchen Umständen vielleicht doch?",
"Besonders spannend wird es, wenn man sich anschließend auf eine etwas ungewöhnliche Übung einlässt: **Man interviewt seine selbst erfundene Figur.**",
"Das klingt zunächst vielleicht ein wenig seltsam. Schließlich weiß man doch, was man sich bei der Figur gedacht hat. Aber genau darin liegt der Reiz! Versuche, dich in deine Figur hineinzuversetzen, und stelle ihr Fragen, die mit der eigentlichen Romanhandlung zunächst gar nichts zu tun haben.",
"!Wie sieht ein ganz normaler Sonntag für sie aus? Was bestellt sie im Restaurant? Worüber kann sie herzlich lachen? Wie reagiert sie, wenn jemand ihr den Parkplatz wegnimmt? Was tut sie, wenn sie nicht schlafen kann? Welches Geheimnis würde sie niemals freiwillig verraten?",
"Schreibe die Antworten möglichst spontan aus der Perspektive deiner Figur auf. Vielleicht überrascht sie dich sogar mit einer Antwort, die du selbst nicht erwartet hast.",
"Gerade solche scheinbar nebensächlichen Details machen eine literarische Figur lebendig. Denn Menschen bestehen schließlich nicht nur aus ihren großen Entscheidungen und dramatischen Erlebnissen, sondern auch aus kleinen Gewohnheiten, Eigenheiten, Widersprüchen und alltäglichen Marotten.",
"**Je besser du deine Figuren kennst, desto glaubwürdiger werden sie in deinem Text handeln.** Manchmal entwickeln sie dabei sogar ein Eigenleben: Sie reagieren anders, als du es ursprünglich geplant hattest, widersetzen sich deinen Vorstellungen und eröffnen ganz neue Möglichkeiten für die Geschichte.",
"Das ist kein Problem, sondern ein gutes Zeichen. Es bedeutet, dass deine Figuren allmählich zu eigenständigen Persönlichkeiten werden.",
"Besonderer Spaß am Schreiben entsteht, wenn du nicht konstruierst, sondern „wenn es dich schreibt!“"]
KOPF=[("Name der Figur",""),("Rolle in der Geschichte","Protagonistin, Antagonist, Nebenfigur etc."),("Alter",""),("Geburtsort und Wohnort",""),("Beruf / Tätigkeit",""),("Familienstand / Familiensituation","")]
BOGEN=[("Äußeres Erscheinungsbild",["Wie sieht meine Romanfigur aus?","Körpergröße und Statur?","Haarfarbe, Augenfarbe, besondere Merkmale?","Wie kleidet sie sich?","Hat sie eine auffällige Geste, Mimik oder Körperhaltung?","Wie wirkt sie auf fremde Menschen?","Wie möchte sie auf andere wirken?"],""),
("Herkunft und Vergangenheit",["Wo ist meine Romanfigur aufgewachsen?","Wie war ihre Kindheit?","Welche Beziehung hatte sie zu ihren Eltern?","Gibt es Geschwister oder andere wichtige Bezugspersonen?","Welche Erlebnisse haben sie besonders geprägt?","Gab es einen Wendepunkt in ihrem Leben?","Was aus ihrer Vergangenheit belastet sie bis heute?"],""),
("Persönlichkeit und Charakter",["Was sind ihre drei wichtigsten Charaktereigenschaften?","Was sind ihre größten Stärken?","Was sind ihre größten Schwächen?","Ist sie eher introvertiert oder extrovertiert?","Ist sie spontan oder plant sie alles?","Wie geht sie mit Kritik um?","Kann sie Fehler zugeben?","Wie verhält sie sich in Konflikten?","Was bringt sie zum Lachen?","Was macht sie wütend?"],""),
("Wünsche, Ziele und Ängste",["Was wünscht sich meine Romanfigur am meisten?","Was ist ihr wichtigstes Lebensziel?","Was möchte sie unbedingt erreichen?","Wovor hat sie am meisten Angst?","Was würde sie niemals verlieren wollen?","Was steht ihr selbst im Weg?","Was würde sie für ihr Ziel opfern?","Was braucht sie wirklich, auch wenn sie es selbst nicht weiß?"],"Hier geht es um den Konflikt zwischen „Wants“ und „Needs“."),
("Beziehungen zu anderen Menschen",["Hat sie einen Partner oder eine Partnerin?","Wer ist ihr wichtigster Mensch?","Wem vertraut sie?","Mit wem hat sie Schwierigkeiten?","Wie verhält sie sich gegenüber Fremden?","Kann sie Nähe zulassen?","Wie geht sie mit Verrat um?","Gibt es jemanden, dem sie etwas verheimlicht?"],""),
("Überzeugungen und Geheimnisse",["Welche Werte vertritt sie?","Was hält sie für richtig und falsch?","Gibt es etwas, woran sie fest glaubt?","Welche Vorurteile hat sie?","Hat sie ein Geheimnis?","Gibt es etwas, wofür sie sich schämt?","Welche Wahrheit möchte sie nicht wahrhaben?","Was würde passieren, wenn ihr Geheimnis ans Licht käme?"],""),
("Alltag und persönliche Eigenheiten",["Wie beginnt sie ihren Tag?","Was isst und trinkt sie besonders gern?","Welche Musik hört sie?","Was liest oder schaut sie?","Hat sie ein Hobby?","Was tut sie, wenn sie allein ist?","Welche Angewohnheit hat sie?","Was kann sie überhaupt nicht leiden?","Was würde man niemals von ihr erwarten?"],""),
("Die Figur im Verlauf der Geschichte",["Was ist ihre Ausgangssituation?","Was bringt die Handlung ins Rollen?","Welches Problem muss sie bewältigen?","Was steht auf dem Spiel?","Welche inneren Konflikte muss sie überwinden?","Welche Entscheidungen muss sie treffen?","Wie verändert sie sich im Laufe der Geschichte?","Was hat sie am Ende gelernt – oder auch nicht?"],"Dass sie eine Entwicklung durchmacht, ist für den Spannungsbogen sehr wichtig!")]
SATZ=["Meine Romanfigur in einem Satz","Das Wichtigste, was man über sie wissen sollte","Was sie selbst über sich denkt","Was andere über sie denken","Was ich als Autorin / Autor über sie weiß, was die Leser zunächst noch nicht wissen"]
FRAGEN=["Wie sieht ein ganz gewöhnlicher Tag in deinem Leben aus?","Was machst du am liebsten, wenn du einen freien Tag hast?","Was ist das Erste, woran du morgens denkst?","Was bringt dich zuverlässig zum Lachen?","Was kannst du überhaupt nicht ausstehen?","Welche Menschen magst du auf Anhieb – und welche nicht?","Was war die peinlichste Situation, die du je erlebt hast?","Welche Angewohnheit würdest du gern loswerden?","Was würdest du tun, wenn du plötzlich eine Million Euro gewinnen würdest?","Wann hast du zuletzt gelogen – und warum?","Gibt es etwas, das du bereust?","Was würdest du niemals jemandem erzählen?","Welche Entscheidung in deinem Leben würdest du gern rückgängig machen?","Was bedeutet für dich Glück?","Was würdest du tun, wenn du einen Tag lang unsichtbar wärst?","Wie reagierst du, wenn dich jemand ungerecht behandelt?","Was denken andere über dich, was deiner Meinung nach überhaupt nicht stimmt?","Was ist deine größte Schwäche?","Was würdest du tun, wenn du wüsstest, dass du nicht scheitern kannst?","Was müsste passieren, damit du alles bisher Erreichte aufgibst?"]
RAT="Wenn du deinem jüngeren Ich nur einen einzigen Rat geben könntest, welcher wäre das?"
GEGNER=["Gerade bei einem Roman mit zwei zentralen Figuren finde ich es besonders interessant, beide Charakterbögen miteinander zu vergleichen.",
"Ein guter Antagonist ist nicht einfach nur der Bösewicht der Geschichte. Er sollte nachvollziehbare Motive, Wünsche, Ängste und vielleicht sogar gute Gründe für sein Handeln haben. Interessant wird es, wenn Protagonistin und Antagonist sich in manchen Eigenschaften ähnlicher sind, als ihnen lieb ist.",
"!Daher: Lege für beide Romanfiguren einen Charakterbogen an und schau dann, wo Ähnlichkeiten sind.",
"Vielleicht haben beide einmal ähnliche Ziele verfolgt, aber unterschiedliche Erfahrungen gemacht. Vielleicht kämpft der Antagonist sogar für etwas, das die Protagonistin ebenfalls für richtig hält – nur mit anderen Mitteln."]
# KI-generierte, erfundene Figuren (von Hans Fries erstellt), liegen neben der Seite
def paar(druck=False):
    import base64
    q=lambda n:"data:image/jpeg;base64,"+base64.b64encode(open(os.path.join(Z,n+".jpg"),"rb").read()).decode() if druck else n+".jpg"
    k=lambda n,t,alt:f'<div><img src="{q(n)}" width="960" height="720" alt="{alt}"{"" if druck else " loading=lazy"}><b>{t}</b></div>'
    return '<figure class="paar"><div class="pz">'+k("protagonistin","Protagonistin","Erfundene Romanfigur: Frau um die 40 im dunkelgrünen Wollmantel an einem regnerischen Hafen")+k("antagonist","Antagonist","Erfundene Romanfigur: Mann um die 50 im dunklen Mantel am selben Hafen")+'</div><figcaption>Was verbindet die beiden? Erfundene Figuren, Bilder KI-generiert</figcaption></figure>'
P=lambda L:"\n".join(f'<p{" class=bsp" if s[0]=="!" else ""}>{fett(s.lstrip("!"))}</p>' for s in L)
CSS=re.search(r"<style>(.*?)</style>",C.seite(),re.S)[1]+'''
.paar{margin:22px 0}.pz{display:grid;grid-template-columns:1fr 1fr;gap:12px}.pz img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:14px}.pz b{display:block;text-align:center;font:600 15px Inter,sans-serif;margin-top:6px}.paar figcaption{font:14px/1.45 Inter,sans-serif;color:var(--muted);margin-top:6px;text-align:center}
.kopfz{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px}.vor input{display:block;width:100%;min-height:46px;margin-top:6px;padding:0 12px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:16px Inter,sans-serif}.kopfz label{margin:0!important}.kopfz small,.hin{font:13.5px/1.45 Inter,sans-serif;color:var(--muted)}
.vor details{border:1px solid var(--line);border-radius:14px;background:var(--bg);padding:0 14px;margin-top:10px}.vor summary{cursor:pointer;padding:13px 0;font:600 17px/1.3 Inter,sans-serif}.vor details[open]{padding-bottom:14px}.vor details ul{margin:0 0 6px;padding-left:20px;font:16px/1.5 Inter,sans-serif}.vor details li{margin:3px 0}.voll::after{content:" ✓";color:#2e8b57}
.wahl{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.wahl button{flex:1 1 130px;min-height:48px;border-radius:12px;border:2px solid var(--line);background:var(--bg);color:inherit;font:600 15px Inter,sans-serif;cursor:pointer}.wahl [aria-pressed=true]{border-color:var(--accent);box-shadow:0 0 0 3px #e9a42a44}
.vgl{display:grid;gap:12px}.vgl>div{border:1px solid var(--line);border-radius:14px;background:var(--bg);padding:12px 14px}.vgl h3{margin:0 0 6px;font-size:18px}.vgl .z{display:grid;grid-template-columns:1fr 1fr;gap:14px;font:15px/1.5 Inter,sans-serif}.vgl .z b{display:block;font-size:13px;color:var(--muted)}.vgl p{margin:2px 0;white-space:pre-wrap;overflow-wrap:anywhere}
@media print{.vor{display:none}.vor.druck{display:block}.vor details{border:0;padding:0}.vor details>*{display:block}.vor textarea,.vor input{border:0;border-bottom:1px solid #999;border-radius:0}.wahl{display:none!important}}'''
KOPFZEILE='<div class="top"><a href="/">Literarisches Trio · books to read</a><a href="/coaching/">🎯 Coaching-Portal</a></div>'
FUSS='<footer>Literarisches Trio · <a href="/rechtliches.html#impressum">Impressum</a> · <a href="/rechtliches.html#datenschutz">Datenschutz</a></footer>'
def kopf(titel,beschr,url,art=True):
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(titel)}</title><meta name="description" content="{e(beschr)}"><link rel="canonical" href="{url}"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="stylesheet" href="/fonts/fonts.css">
'''+(f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"Figuren für einen Roman entwerfen","author":{{"@type":"Person","name":"Claudia-Maria Schneider"}},"inLanguage":"de","datePublished":"2027-01-02"}}</script>\n' if art else "")
def seite():
    k="".join(f'<label><b>{e(n)}</b>{f" <small>{e(h)}</small>" if h else ""}<input data-b="k{i}" maxlength="200"></label>' for i,(n,h) in enumerate(KOPF))
    b="".join(f'<details><summary>{i}. {e(n)}</summary><ul>{"".join(f"<li>{e(q)}</li>" for q in Q)}</ul>{f"<p class=hin>{e(h)}</p>" if h else ""}<textarea rows="4" data-b="b{i}" aria-label="{e(n)}" placeholder="Deine Notizen"></textarea></details>' for i,(n,Q,h) in enumerate(BOGEN,1))
    s="".join(f'<label><b>{e(n)}</b><textarea rows="2" data-b="s{i}"></textarea></label>' for i,n in enumerate(SATZ))
    f="".join(f'<label><b>{i}. {e(q)}</b><textarea rows="2" data-b="i{i}"></textarea></label>' for i,q in enumerate(FRAGEN,1))
    return kopf("Romanfiguren entwerfen: Charakterbogen und Interview | Claudia-Maria Schneider · Literarisches Trio","Schreibcoach Claudia-Maria Schneider zeigt, wie Romanfiguren lebendig werden: mit Charakterbogen, Figuren-Interview und einer Übung für Protagonistin und Antagonist. Mit PDF zum Ausfüllen.",URL)+f'''<style>{CSS}</style></head><body>
{KOPFZEILE}
<main class="wrap"><p class="kick">Schreibcoaching · Methode 2</p><h1>Figuren für einen Roman entwerfen</h1><p class="por">Wie geht das? Von Claudia-Maria Schneider, Autorin und Schreibcoach.</p>
<div class="acts"><button type="button" class="btn gold" id="voz" hidden>🔊 Anhören</button><a class="btn gold" href="romanfiguren.pdf" download>📄 PDF zum Ausdrucken</a><a class="btn" href="creating-characters.pdf" lang="en" download>📄 PDF in English</a><a class="btn" href="#bogen">Charakterbogen</a><a class="btn" href="#interview">Interview</a><a class="btn" id="mp3" href="romanfiguren.mp3" download hidden>⬇ Hördatei (MP3)</a></div>
<p class="klein"><span id="vozN" hidden>Gelesen von einer KI-Stimme, nicht von Claudia-Maria Schneider selbst. Tippen Sie einen Absatz an, um ab dort zu hören. </span>© Claudia-Maria Schneider</p>
{foto("f_start").replace(" loading=lazy","")}
<article id="texto">
{P(INTRO)}
<h2>Eine zusätzliche Übung für Protagonistin und Antagonist</h2>
{foto("f_gegner")}
{P(GEGNER[:3])}
{paar()}
{P(GEGNER[3:])}
</article>
<section class="vor" id="bogen"><div class="nd">{foto("f_bogen")}</div><h2>Der Charakterbogen</h2><p style="margin:0"><i>Eine Figur kennenlernen – von außen und von innen.</i></p><p class="klein nd" style="margin:6px 0 0">Lege zwei Figuren an und vergleiche sie. Deine Notizen bleiben auf diesem Gerät.</p>
<div class="wahl"><button type="button" data-fig="1">Figur 1</button><button type="button" data-fig="2">Figur 2</button><button type="button" data-fig="v">⚖️ Vergleichen</button></div>
<div id="felder"><div class="kopfz">{k}</div>{b}<h3>9. Meine Romanfigur in einem Satz</h3>{s.replace("<label><b>Meine Romanfigur in einem Satz</b>",'<label><b class="nd">In einem Satz</b>',1)}</div><div id="vgl" class="vgl" hidden></div>
<div class="acts"><button class="btn gold" type="button" data-druck="bogen">🖨 Drucken / als PDF</button><button class="btn" type="button" data-kop="bogen">Text kopieren</button></div><p class="klein" role="status" data-m="bogen"></p></section>
{foto("f_koffer")}
<section class="vor" id="interview"><div class="nd">{foto("f_interview")}</div><h2>Interview mit meiner Romanfigur</h2><p style="margin:0"><i>Ein Gespräch jenseits der eigentlichen Romanhandlung.</i></p><p class="klein nd" style="margin:6px 0 0">Antworte spontan und in der Ich-Form deiner Figur: <b id="wer"></b></p><div class="wahl"><button type="button" data-fig="1">Figur 1</button><button type="button" data-fig="2">Figur 2</button></div>
{f}<label><b>Zum Schluss: {e(RAT)}</b><textarea rows="3" data-b="i21"></textarea></label>
<div class="acts"><button class="btn gold" type="button" data-druck="interview">🖨 Drucken / als PDF</button><button class="btn" type="button" data-kop="interview">Text kopieren</button></div><p class="klein" role="status" data-m="interview"></p></section>
<div class="acts"><a class="btn dark" href="/literaturkreis.html#mit">👥 Im Literaturkreis ausprobieren</a><a class="btn" href="/coaching/speedplotten/">⚡ Methode 1: Speedplotten</a></div></main>
{FUSS}
<button type="button" class="btn dark" id="vozB" hidden>❚❚ Pause</button>
<script>
(()=>{{const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],K="lz_romanfiguren",esc=v=>String(v||"").replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]));
let D={{1:{{}},2:{{}}}},f="1";try{{D=Object.assign(D,JSON.parse(localStorage.getItem(K)||"{{}}"))}}catch(e){{}}
const F=$$("[data-b]"),hoch=t=>{{if(t.tagName==="TEXTAREA"){{t.style.height="auto";if(t.value)t.style.height=t.scrollHeight+2+"px"}}}},name=i=>(D[i].k0||"").trim()||"Figur "+i;
const titel=t=>{{const d=t.closest("details");return d?d.querySelector("summary").textContent:t.parentElement.querySelector("b").textContent}};
function haken(){{$$("#bogen details").forEach(d=>d.querySelector("summary").classList.toggle("voll",!!d.querySelector("textarea").value.trim()));$$("[data-fig='1'],[data-fig='2']").forEach(b=>b.textContent=name(b.dataset.fig));$("#wer").textContent=name(f==="v"?"1":f)}}
function zeige(n){{f=n;$$("[data-fig]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.fig===n||n==="v"&&b.closest("#interview")&&b.dataset.fig==="1"?"true":"false"));$("#felder").hidden=n==="v";$("#vgl").hidden=n!=="v";const q=n==="v"?"1":n;F.forEach(t=>{{t.value=D[q][t.dataset.b]||"";hoch(t)}});haken();
 if(n==="v"){{const B=F.filter(t=>t.closest("#felder")).map(t=>[titel(t),D[1][t.dataset.b],D[2][t.dataset.b]]).filter(x=>x[1]||x[2]);$("#vgl").innerHTML=B.length?B.map(x=>`<div><h3>${{esc(x[0])}}</h3><div class="z"><div><b>${{esc(name(1))}}</b><p>${{esc(x[1])||"–"}}</p></div><div><b>${{esc(name(2))}}</b><p>${{esc(x[2])||"–"}}</p></div></div></div>`).join("")+"<p><b>Wo sind sich die beiden ähnlicher, als ihnen lieb ist?</b></p>":"<p>Fülle zuerst die Bögen der beiden Figuren aus, dann stehen sie hier nebeneinander.</p>"}}}}
F.forEach(t=>t.addEventListener("input",()=>{{D[f==="v"?"1":f][t.dataset.b]=t.value;hoch(t);haken();try{{localStorage.setItem(K,JSON.stringify(D))}}catch(e){{}}}}));
$$("[data-fig]").forEach(b=>b.onclick=()=>zeige(b.dataset.fig));$$("#bogen details").forEach(d=>d.addEventListener("toggle",()=>hoch(d.querySelector("textarea"))));
$$("[data-druck]").forEach(b=>b.onclick=()=>{{const s=$("#"+b.dataset.druck),zu=[...s.querySelectorAll("details:not([open])")];s.classList.add("druck");zu.forEach(d=>d.open=true);s.querySelectorAll("textarea").forEach(hoch);setTimeout(()=>{{print();s.classList.remove("druck");zu.forEach(d=>d.open=false)}},80)}});
$$("[data-kop]").forEach(b=>b.onclick=async()=>{{const w=b.dataset.kop,m=$(`[data-m="${{w}}"]`),q=f==="v"?"1":f;try{{await navigator.clipboard.writeText(name(q)+"\\n\\n"+F.filter(t=>t.closest("#"+w)&&D[q][t.dataset.b]).map(t=>titel(t)+"\\n"+D[q][t.dataset.b]).join("\\n\\n"));m.textContent="Kopiert."}}catch(e){{m.textContent="Kopieren ist hier nicht möglich."}}}});
zeige("1")}})();
</script>
<script src="/hoerbuch.js" defer></script>
</body></html>
'''
def pdfhtml():
    import segno;q=segno.make(URL,error="m").svg_inline(scale=3,dark="#17423b",light=None,border=0)
    st=re.search(r"<style>(.*?)</style>",C.pdfhtml(),re.S)[1]+'''.paar{margin:9pt 0}.pz{display:grid;grid-template-columns:1fr 1fr;gap:10pt}.pz b{display:block;text-align:center;font-size:11pt;margin-top:3pt}.paar figcaption{text-align:center}.abs{break-inside:avoid;margin-top:12pt}.abs h3{margin:0 0 3pt;font-size:13.5pt;color:#17423b}.abs ul{columns:2;column-gap:16pt;font-size:11pt;line-height:1.35;margin:0}.abs li{break-inside:avoid}.l{display:block;height:19pt;border-bottom:.7pt solid #a9a99c}.hin{font-style:italic;font-size:10.5pt;color:#5b6360;margin:3pt 0 0}.kz{display:grid;grid-template-columns:1fr 1fr;gap:10pt 18pt;margin-top:8pt}.kz div{border-bottom:.7pt solid #a9a99c;padding-bottom:15pt}.kz small{display:block;color:#5b6360;font-size:9.5pt}.fr{break-inside:avoid;margin-top:9pt}.fr .l{height:16pt}.seite{break-before:page}.seite h2{margin-top:0}'''
    l=lambda n:'<span class="l"></span>'*n
    bo="".join(f'<div class="abs"><h3>{i}. {e(n)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in Q)}</ul>{f"<p class=hin>{e(h)}</p>" if h else ""}{l(5)}</div>' for i,(n,Q,h) in enumerate(BOGEN,1))
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Figuren für einen Roman entwerfen – Claudia-Maria Schneider</title><style>{st}</style></head><body><div class="kopf"><div><p style="font:10pt 'Liberation Sans',sans-serif;color:#5b6360">Literarisches Trio · Schreibcoaching</p><h1 style="font-size:27pt">Figuren für einen Roman entwerfen</h1><p>Wie geht das?</p><p><b>Claudia-Maria Schneider</b>, Autorin und Schreibcoach</p></div><a class="qr" href="{URL}">{q}Scannen oder antippen und online ausfüllen</a></div>
{pfoto("f_start",1500,430,"band")}{P(INTRO)}
<h2>Eine zusätzliche Übung für Protagonistin und Antagonist</h2>{P(GEGNER[:3])}{paar(True)}{P(GEGNER[3:])}
<section class="seite">{pfoto("f_bogen",1500,620,"band")}<h2>Der Charakterbogen</h2><p style="margin:0"><i>Eine Figur kennenlernen – von außen und von innen.</i> Für zwei Figuren druckst du die Seiten zweimal aus.</p><div class="kz">{"".join(f"<div><b>{e(n)}:</b>{f'<small>({e(h)})</small>' if h else ''}</div>" for n,h in KOPF)}</div>{bo}
<div class="abs"><h3>9. Meine Romanfigur in einem Satz</h3>{l(2)}</div>{"".join(f'<div class="fr"><b>{e(n)}:</b>{l(2)}</div>' for n in SATZ[1:])}{pfoto("f_koffer",1500,480,"bild")}</section>
<section class="seite">{pfoto("f_interview",1500,330,"band")}<h2>Interview mit meiner Romanfigur</h2><p style="margin:0"><i>Ein Gespräch jenseits der eigentlichen Romanhandlung.</i></p>{"".join(f'<div class="fr"><b>{i}.</b> {e(x)}{l(2)}</div>' for i,x in enumerate(FRAGEN,1))}<div class="fr"><b>Zum Schluss:</b> {e(RAT)}{l(3)}</div></section></body></html>'''
def portal():
    karte=lambda k,u,nr,t,x,z:f'<a class="karte" href="{u}">{re.sub(r"<figcaption>.*?</figcaption>","",foto(k))}<span class="nr">{nr}</span><b>{e(t)}</b><span>{e(x)}</span><i>{e(z)}</i></a>'
    return kopf("Coaching-Portal: Schreibmethoden zum Ausprobieren | Literarisches Trio","Kostenlose Schreibmethoden von Claudia-Maria Schneider: Speedplotten und Romanfiguren entwerfen. Mit Anleitung, PDF und Vorlagen zum Ausfüllen.","https://eu-b2r.com/coaching/",False)+f'''<style>{CSS}
.karten{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:18px;margin:24px 0}}.karte{{display:block;border:1px solid var(--line);border-radius:18px;padding:14px 16px 18px;text-decoration:none;color:inherit;background:var(--bg)}}.karte .foto{{margin:0 0 12px}}.karte b{{display:block;font:700 25px/1.2 "Playfair Display",Georgia,serif;margin:2px 0 6px}}.karte i{{display:block;font:600 15px Inter,sans-serif;margin-top:10px;text-decoration:underline}}.nr{{font:600 14px Inter,sans-serif;color:var(--muted)}}</style></head><body>
<div class="top"><a href="/">Literarisches Trio · books to read</a><a href="/literaturkreis.html#mit">👥 Literaturkreise</a></div>
<main class="wrap" style="max-width:900px"><p class="kick">Coaching-Portal</p><h1>Schreibmethoden zum Ausprobieren</h1><p class="por">Von Claudia-Maria Schneider, Autorin und Schreibcoach. Kostenlos und ohne Anmeldung.</p>
<div class="karten">{karte("start","/coaching/speedplotten/","Methode 1","Speedplotten","In 7 Schritten zur eigenen Geschichte. Schnell eine spannende Handlung entwickeln, allein oder in der Gruppe.","Lesen, anhören, PDF")}{karte("f_bogen","/coaching/romanfiguren/","Methode 2","Romanfiguren entwerfen","Mit Charakterbogen und Interview werden deine Figuren lebendig. Dazu eine Übung für Protagonistin und Antagonist.","Lesen, online ausfüllen, PDF")}</div>
<p class="klein">Fotos: Aaron Burden, okeykat / Unsplash</p><div class="acts"><a class="btn dark" href="/literaturkreis.html#mit">👥 Im Literaturkreis ausprobieren</a><a class="btn" href="/#coaching">Persönliches Coaching</a></div></main>
{FUSS}</body></html>
'''
if __name__=="__main__":
    open(os.path.join(Z,"index.html"),"w",encoding="utf-8").write(seite());open(os.path.join(C.B,"coaching/index.html"),"w",encoding="utf-8").write(portal())
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.set_content(pdfhtml());g.wait_for_timeout(300)
        g.pdf(path=os.path.join(Z,"romanfiguren.pdf"),prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template="<span></span>",footer_template='<div style="font:8px sans-serif;color:#777;width:100%;padding:0 20mm;display:flex;justify-content:space-between"><span>© Claudia-Maria Schneider · eu-b2r.com</span><span class="pageNumber"></span></div>');b.close()
