# -*- coding: utf-8 -*-
R='الملف: ص '
POINTS=[]

POINTS.append({'h':'Importance of studying dentition — أهمية دراسة الأسنان وأنواعها',
 'body':'''
<h3>Dentation (section 9) :</h3>
<h3>Importance of studying dentition</h3>
<p>1). examine the <b>left teeth at the scene of crime</b>. &nbsp; 2). know the <b>external features of the teeth of each animal species</b>.<br>
3). <b>identify the age of animals</b> through teeth examination. &nbsp; 4). identify the <b>different formula of temporary and permanent teeth</b></p>
<p><b>Type of temporary teeth</b>: incisor (central, lateral, corner, medial in cattle), premolar teeth (3 pairs).</p>
<p><b>Type of permanent teeth</b>: incisor (central, lateral, corner, medial in cattle), premolar teeth (3 pairs), molar teeth (3 pairs), canine.</p>
<div class="nb"><b>N.B</b>: <b>I = incisor &nbsp; C = canine &nbsp; p = premolar &nbsp; M = molar.</b></div>
''',
 'qs':[
  {'t':'mcq','q':'In the dental formula, the letter M means:','o':['milk teeth','molar','medial','maxilla'],'a':1,'aText':'<b>I = incisor, C = canine, p = premolar, M = molar.</b>','ref':R+'23'},
  {'t':'mcq','q':'Temporary teeth include:','o':['incisors, premolars (3 pairs)','incisors, premolars and molars','incisors and canines only','molars only'],'a':0,'aText':'Temporary teeth: incisor (central, lateral, corner, medial in cattle) and premolar teeth (3 pairs).','ref':R+'23'},
  {'t':'mcq','q':'Permanent teeth include all EXCEPT:','o':['incisor','premolar','molar','nothing — all are permanent'],'a':3,'aText':'Permanent teeth: incisor (central, lateral, corner, medial in cattle), premolar (3 pairs), molar (3 pairs), canine.','ref':R+'23'},
  {'t':'fill','q':'Temporary teeth = incisors + ______ (3 pairs), while permanent teeth add ______ (3 pairs) and ______.','aText':'premolar — molar (3 pairs) and <b>canine</b>.','ref':R+'23'},
  {'t':'oral','q':'What is the importance of studying dentition in forensic medicine?','aText':'1) To examine the left teeth at the scene of crime. 2) To know the external features of the teeth of each animal species. 3) To identify the age of animals through teeth examination. 4) To identify the different formula of temporary and permanent teeth.','ref':R+'23'},
 ]})

POINTS.append({'h':'Dental formula — الحصان والبقرة والغنم',
 'body':'''
<div class="tbl"><table>
<tr><th>animal</th><th>horse</th><th>cattle</th><th>sheep</th></tr>
<tr><td class="k">Temporary dental formula (milky teeth)</td>
<td>I C P M<br>3 0 3 0 &nbsp;x2 = <b>24</b><br>3 0 3 0</td>
<td>I C P M<br>0 0 3 0 &nbsp;x2 = <b>20</b><br>4 0 3 0</td>
<td><span class="ar">نفس الـ cattle في كل حاجه المختلف كتبته</span></td></tr>
<tr><td class="k">Number of milky teeth</td><td><b>24</b></td><td><b>20</b></td><td></td></tr>
<tr><td class="k">Full milky teeth (complete eruption)</td><td><b>9 to 12 month (1year)</b></td><td><b>One month</b></td><td></td></tr>
<tr><td class="k">Permanent dental formula</td>
<td>I C P M<br>3 1 3 3 &nbsp;x2 = <b>40 (male)</b><br>3 1 3 3<br><br>I C P M<br>3 0 3 3 &nbsp;x2 = <b>36 (female)</b><br>3 0 3 3</td>
<td>I C P M<br>0 0 3 3 &nbsp;x2 = <b>32</b><br>4 0 3 3</td>
<td></td></tr>
<tr><td class="k">Number of permanent teeth</td><td>Male = <b>40</b><br>Female = <b>36</b></td><td><b>32</b></td><td></td></tr>
<tr><td class="k">Full permanent teeth</td><td><b>Up to 5 years</b></td><td><b>Full at 5 years</b></td><td><b>3 years</b></td></tr>
<tr><td class="k">N.B</td>
<td>1). after fiver years dentition are determined by <b>change in dental table</b>.<br>
2). At five years teeth surface become <b>elliptical</b> then become <b>oval or triangular</b> by advanced age<br>
3). after 10 years age was determined by the appearance of <b>galvanine groove in upper corners</b> <span class="ar">مهمى</span></td>
<td>1). After 5 years the age was determined by <b>wearing of the crown</b>.<br>
2). At 10 years the crown are <b>cup shape</b>.<br>
3). The age of cattle can determined by the <b>rings on the horn</b> in horned breeds cattle.<br>
4). First ring appear at 2 years<br>
<b>Age = number of rings + 1</b> <span class="ar">مهم</span></td>
<td>At 7 years incisor become <b>cup shape</b>.</td></tr>
</table></div>
''',
 'qs':[
  {'t':'mcq','q':'The number of milky teeth in the horse is:','o':['20','24','32','36'],'a':1,'aText':'Horse: temporary formula 3 0 3 0 x2 = <b>24</b>; cattle = 20.','ref':R+'24'},
  {'t':'mcq','q':'The number of milky teeth in cattle is:','o':['20','24','32','40'],'a':0,'aText':'Cattle: 0 0 3 0 x2 = <b>20</b>.','ref':R+'24'},
  {'t':'mcq','q':'Complete eruption of milky teeth in the horse occurs at:','o':['one month','9 to 12 months (1 year)','3 years','5 years'],'a':1,'aText':'Horse: full milky teeth <b>9 to 12 month (1 year)</b>; cattle: one month.','ref':R+'24'},
  {'t':'mcq','q':'The number of permanent teeth in a male horse is:','o':['32','36','40','42'],'a':2,'aText':'Horse permanent: <b>male 40</b>, female 36; cattle 32.','ref':R+'24'},
  {'t':'mcq','q':'The number of permanent teeth in a female horse is:','o':['32','36','40','42'],'a':1,'aText':'Female horse = <b>36</b> (formula 3 0 3 3 x2).','ref':R+'24'},
  {'t':'mcq','q':'In cattle, the age can be determined by the rings on the horn, and age equals:','o':['number of rings','number of rings + 1','number of rings + 2','number of rings × 2'],'a':1,'aText':'<b>Age = number of rings + 1</b>; the first ring appears at 2 years.','ref':R+'24'},
  {'t':'mcq','q':'In the horse, after 10 years the age is determined by:','o':['wearing of the crown','appearance of galvanine groove in upper corners','lotus shape disappearance','rings on the horn'],'a':1,'aText':'After 10 years the age is determined by the appearance of <b>galvanine groove in upper corners</b>.','ref':R+'24'},
  {'t':'fill','q':'Full permanent teeth: horse up to ______ years, cattle full at ______ years, sheep ______ years.','aText':'horse <b>5</b> years, cattle full at <b>5</b> years, sheep <b>3</b> years.','ref':R+'24'},
  {'t':'short','q':'Short note on the dental formula of the horse and cattle.','aText':'Horse: temporary 3 0 3 0 x2 = 24, full milky teeth at 9–12 months (1 year); permanent male 3 1 3 3 x2 = 40, female 3 0 3 3 x2 = 36; full permanent up to 5 years; after five years dentition determined by change in the dental table; at five years the surface becomes elliptical then oval or triangular with advanced age; after 10 years by the appearance of the galvanine groove in the upper corners. Cattle: temporary 0 0 3 0 x2 = 20, full milky teeth at one month; permanent 0 0 3 3 x2 = 32, full at 5 years; after 5 years age determined by wearing of the crown; at 10 years the crown is cup shape; age can also be determined by rings on the horn (first ring at 2 years, age = number of rings + 1). Sheep: same as cattle except what is written; full permanent teeth 3 years; at 7 years the incisor becomes cup shape.','ref':R+'24'},
 ]})

POINTS.append({'h':'Dental formula — الجمل والكلب + شكل اللوتس',
 'body':'''
<div class="tbl"><table>
<tr><th>animal</th><th>camel</th><th>dog</th></tr>
<tr><td class="k">Temporary dental formula (milky teeth)</td><td>I C P M<br>1 1 3 0 &nbsp;x2 = <b>22</b><br>3 1 2 0</td><td>I C P M<br>3 1 3 0 &nbsp;x2 = <b>28</b><br>3 1 3 0</td></tr>
<tr><td class="k">Number of milky teeth</td><td><b>22</b></td><td><b>28</b></td></tr>
<tr><td class="k">Full milky teeth (complete eruption)</td><td><b>4-6 month</b></td><td><b>3-6 weeks</b> <span class="ar">موم</span></td></tr>
<tr><td class="k">Permanent dental formula</td><td>I C P M<br>1 1 3 3 &nbsp;x2 = <b>34</b><br>3 1 2 3</td><td>I C P M<br>3 1 4 2 &nbsp;x2 = <b>42</b><br>3 1 4 3</td></tr>
<tr><td class="k">Number of permanent teeth</td><td><b>34</b></td><td><b>42</b></td></tr>
<tr><td class="k">Full permanent teeth</td><td><b>8 years</b></td><td><b>3-6 month except 4<sup>th</sup> premolar 5-7 month</b><br><b>3<sup>rd</sup> molar appear 6-9 month</b></td></tr>
<tr><td class="k">N.B</td><td colspan="2">1). the age was determined by <b>wearing of the crown after 9 months</b>, Crown have a <b>lotus shape</b>.<br>
2). <b>At first year</b>: Little <b>wear in crown</b> and the lotus shape still appear.<br>
3). <b>At 2nd year</b>: Lotus shape disappear from <b>lower centerals</b>.<br>
4). <b>At 3rd year</b>: Lotus shape disappear from <b>lower laterals</b>.<br>
5). <b>At 4th year</b>: lotus disappear from <b>upper centrals</b>.<br>
6). <b>At 5th year</b> lotus shape disappear from <b>upper laterals</b>.</td></tr>
</table></div>
''',
 'qs':[
  {'t':'mcq','q':'The number of milky teeth in the camel is:','o':['22','28','34','42'],'a':0,'aText':'Camel: temporary 1 1 3 0 x2 = <b>22</b>; dog = 28.','ref':R+'24'},
  {'t':'mcq','q':'The number of permanent teeth in the dog is:','o':['28','32','34','42'],'a':3,'aText':'Dog permanent 3 1 4 2 x2 = <b>42</b>; camel 34.','ref':R+'25'},
  {'t':'mcq','q':'Full milky teeth (complete eruption) in the dog occurs at:','o':['3-6 weeks','4-6 months','9-12 months','3-6 months'],'a':0,'aText':'Dog: full milky teeth at <b>3-6 weeks</b>; camel 4–6 months.','ref':R+'24'},
  {'t':'mcq','q':'The crown of the camel tooth has the shape of:','o':['a cup','a lotus','a ring','a triangle'],'a':1,'aText':'The crown has a <b>lotus shape</b>; age determined by wearing of the crown after 9 months.','ref':R+'25'},
  {'t':'mcq','q':'At the 2nd year in the camel, the lotus shape disappears from:','o':['lower centrals','lower laterals','upper centrals','upper laterals'],'a':0,'aText':'2nd year: lower centrals. 3rd year: lower laterals. 4th year: upper centrals. 5th year: upper laterals.','ref':R+'25'},
  {'t':'mcq','q':'In the dog, the 3rd molar appears at:','o':['3-6 weeks','3-6 months','6-9 months','5-7 months'],'a':2,'aText':'Dog full permanent teeth: 3–6 months except 4th premolar 5–7 months; <b>3rd molar appears 6–9 months</b>.','ref':R+'25'},
  {'t':'fill','q':'Full permanent teeth: camel ______ years, dog ______ months except the 4th premolar ______ months.','aText':'camel <b>8 years</b>; dog <b>3-6 months</b> except the 4th premolar <b>5-7 months</b>.','ref':R+'25'},
  {'t':'short','q':'Short note on the dental formula of the camel and dog.','aText':'Camel: temporary 1 1 3 0 x2 = 22, full milky at 4–6 months; permanent 1 1 3 3 x2 = 34, full permanent 8 years. Age determined by wearing of the crown after 9 months; the crown has a lotus shape: at first year little wear and the lotus still appears, at 2nd year it disappears from lower centrals, at 3rd year from lower laterals, at 4th year from upper centrals, at 5th year from upper laterals. Dog: temporary 3 1 3 0 x2 = 28, full milky at 3–6 weeks; permanent 3 1 4 2 x2 = 42, full permanent 3–6 months except the 4th premolar 5–7 months, and the 3rd molar appears 6–9 months.','ref':R+'24–25'},
  {'t':'oral','q':'How can you determine the age of a camel from its teeth?','aText':'By wearing of the crown after 9 months; the crown has a lotus shape. At the first year there is little wear and the lotus shape still appears; at the 2nd year the lotus disappears from the lower centrals; at the 3rd year from the lower laterals; at the 4th year from the upper centrals; at the 5th year the lotus shape disappears from the upper laterals.','ref':R+'25'},
 ]})

SEC={'id':'sec9','num':'sec 9',
'ar':'الأسنان (Dentition)',
'en':'Dentation (section 9)',
'desc':'أهمية دراسة الأسنان، أنواع الأسنان، وجداول الصيغة السنية للحصان والبقرة والغنم والجمل والكلب وتحديد العمر.',
'points':POINTS}
