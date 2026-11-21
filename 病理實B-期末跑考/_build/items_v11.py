# -*- coding: utf-8 -*-
"""v1.1（2026-11-19）新增的題目。
2026-11-19 下午：依使用者指示拿掉 cv19、cv20、cv22、cv23、ur21、ur27（標註遮不乾淨）與 cv24（D43 的陳舊性心肌梗塞和 D44 衝突，以 D44 為準）；
rp17–rp22 標必考（D43 共筆 n10 寫明四片會考，D43 與今年同為張裕煒老師）。
舊的 119 題（v1.0）不動，id 只往後加。
D43：D43 共筆（ex/<note_src>/i-<頁>-<序>.jpg），p＝該份共筆的 PDF 頁碼。
L08：今年講義 L08 造血（l08out/p<頁>_o.jpg 有標註、_m.jpg 講義內嵌原圖沒有標註），p＝講義頁碼。
dx＝診斷英文名（舊診斷沿用網站上的名稱；新診斷在 NEW_DX）。
dis＝三個干擾選項（考卷寫法的英文），一律取同節／同部位。
"""

# ── 新診斷：英文名 → (中文, [看片重點], [鑑別], 當干擾選項時的說明) ──
NEW_DX = {
    "Old myocardial infarction": (
        "陳舊性心肌梗塞",
        ["梗塞區的心肌已被==纖維疤痕（膠原）==取代，顏色比正常心肌淡",
         "梗塞從==心內膜側（endocardial side）==開始，因為缺血時內側最先壞死",
         "冠狀動脈可見粥狀硬化造成的狹窄",
         "交界處殘存心肌，看不到新鮮的嗜中性球浸潤"],
        ["和 7–10 天的心肌梗塞比：那時還是含新生微血管的肉芽組織，這裡已是成熟的膠原疤痕",
         "D43 共筆（張凱博老師）的玻片名稱：Heart, old myocardial infarct associated with coronary artery atherosclerosis"],
        "陳舊性心肌梗塞是心內膜側的心肌被膠原疤痕取代，這張不是。"),
    "Aortic dissection": (
        "主動脈剝離", [], [],
        "主動脈剝離要看到中層被血撕開成兩層、假腔內有血，這張不是。"),
    "Castleman disease": (
        "卡斯特曼病",
        ["淋巴結內到處都是淋巴濾泡，但==生發中心變小、萎縮==",
         "外圍==殼層（mantle zone）變得很厚==，小淋巴球一層層圍繞成==洋蔥皮樣（onion skin）==",
         "萎縮的生發中心內有粉紅色的玻璃樣物質（hyaline material）",
         "濾泡之間==血管很多==；沒有成片的漿細胞＝==玻璃樣血管型（hyaline vascular type）=="],
        ["和反應性淋巴增生比：受刺激的正常濾泡是生發中心大、殼層薄，這裡剛好相反",
         "被視為一種增生，不是淋巴瘤；單中心型完整切除常可治癒（L08 p.4–9）"],
        "卡斯特曼病是生發中心萎縮、殼層增厚呈洋蔥皮樣、濾泡間血管多，這張不是。"),
    "Gastric MALT lymphoma": (
        "胃的黏膜相關淋巴組織淋巴瘤",
        ["胃黏膜（gastric mucosa）==整片被淋巴球佔據==，腺體只剩邊緣幾個",
         "腺體被淋巴球==擠開、取代==",
         "淋巴球==小到中等==，核圓或稍不規則，排列很密",
         "可見一小團腺體上皮被淋巴球包圍"],
        ["和幽門螺旋桿菌胃炎比：胃炎的淋巴球是一團一團聚集，不會整片取代黏膜",
         "屬於邊緣區淋巴瘤（marginal zone lymphoma），和 H. pylori 有關，早期除菌後常會消退（L08 p.15–19）"],
        "MALT 淋巴瘤是胃黏膜整片被小到中等的淋巴球取代、腺體被擠開，這張不是。"),
    "Plasmacytoma": (
        "漿細胞瘤",
        ["淋巴結或軟組織==幾乎整顆被同一種細胞取代==，顏色很均勻",
         "整片==漿細胞（plasma cell）==：細胞質多、==核偏一邊（eccentric nucleus）==",
         "核旁有一塊淡染區＝==核旁淡染（perinuclear clearing）==",
         "邊緣可能還留幾個淋巴濾泡"],
        ["和漿細胞骨髓瘤比：骨髓瘤在骨髓內；這片的核較規則且不大（L08 p.24）",
         "骨外的孤立性漿細胞瘤很少擴散，常在口鼻咽與鼻竇（L08 p.20–24）"],
        "漿細胞瘤是整片核偏一邊的漿細胞取代淋巴結，這張不是。"),
    "Acute lymphoblastic leukemia": (
        "急性淋巴母細胞白血病",
        ["骨小樑之間充滿==淋巴母細胞（lymphoblast）==，幾乎看不到脂肪（hypercellular）",
         "細胞==大小相近==，正常造血被取代",
         "==細胞質很少==、核排列很密、染色質細點狀，==核仁小、不明顯==",
         "低倍看起來和 AML 差不多"],
        ["和 AML 比：骨髓母細胞的細胞質比較多、核仁較明顯；但只看 H&E 不能確定，要靠免疫標記（L08 p.57）",
         "和 CLL 比：CLL 是成熟的小淋巴球，ALL 是不成熟的母細胞"],
        "急性淋巴母細胞白血病是骨髓被細胞質很少、大小一致的淋巴母細胞塞滿，這張不是。"),
    "Essential thrombocythemia": (
        "原發性血小板增多症",
        ["脂肪==還很多==，骨髓細胞只輕微增加",
         "==巨核細胞（megakaryocyte）明顯增加==，常好幾顆聚在一起",
         "巨核細胞==特別大==（約 40 µm，正常 20–25 µm），核分成好幾葉"],
        ["和 CML 比：CML 脂肪只剩小洞、充滿顆粒球；ET 脂肪還多，主要是巨核細胞增加",
         "約一半有 JAK2 突變（L08 p.68–72）"],
        "原發性血小板增多症是脂肪還多、但巨大的巨核細胞明顯增加，這張不是。"),
}

# 新加的干擾選項（考卷寫法）→ 說明
NEW_OPT = {
    "Old myocardial infarction": NEW_DX["Old myocardial infarction"][3],
    "Aortic dissection": NEW_DX["Aortic dissection"][3],
    "Castleman disease": NEW_DX["Castleman disease"][3],
    "Gastric MALT lymphoma": NEW_DX["Gastric MALT lymphoma"][3],
    "Plasmacytoma": NEW_DX["Plasmacytoma"][3],
    "Acute lymphoblastic leukemia": NEW_DX["Acute lymphoblastic leukemia"][3],
    "Essential thrombocythemia": NEW_DX["Essential thrombocythemia"][3],
}
NEW_ZH = {k: v[0] for k, v in NEW_DX.items()}

H = "Hemangioma"; AS = "Angiosarcoma"; OMI = "Old myocardial infarction"; AD = "Aortic dissection"
CH = "Chondroma"; CR = "Cryptococcosis"; SQ = "Lung squamous cell carcinoma"; AD_L = "Lung adenocarcinoma"
UC = "Renal pelvis urothelial carcinoma"; PCA = "Prostatic adenocarcinoma"; CC = "Clear cell renal cell carcinoma"
PR = "Papillary renal cell carcinoma"; ON = "Oncocytoma"; AMLK = "Angiomyolipoma of kidney"
CIR = "Liver cirrhosis"; HCC = "Hepatocellular carcinoma"; HCCC = "Hepatocellular carcinoma and liver cirrhosis"
MUC = "Colon, mucinous adenocarcinoma"; CA = "Colon, adenocarcinoma, poorly differentiated"
HEM = "Hemorrhoid"; APP = "Acute appendicitis with parasite infection"
LEI = "Leiomyoma of uterus"; CX = "Squamous cell carcinoma of uterine cervix"; GS = "Gestational sac"
IDC = "Invasive ductal carcinoma of breast"

D43 = [
    # ── 心血管：D43 n08（張凱博老師；今年是廖哲琦老師）──
    dict(id="cv21", dx=AS, note_src="d43n08", img="004-005", p=4,
         note="中倍：腫瘤邊界不清楚，往周圍組織浸潤", dis=[H, "Kaposi sarcoma", "Myxoma"]),
    dict(id="cv25", dx=AD, note_src="d43n08", img="008-012", p=8,
         note="病灶：主動脈中層被撕開，裂隙內灌入血液（紅色部分）",
         dis=["Atherosclerosis with vulnerable plaque", "Syphilitic aortitis", "Takayasu arteritis"]),

    # ── 呼吸：D43 n10（張裕煒老師，和今年同一位）──
    dict(id="rp17", must="D43 共筆 n10 p.1 寫明「以下四片會考」（D43 與今年同為張裕煒老師）", dx=CH, note_src="d43n10", img="002-001", p=2,
         note="低倍：粉紅色均質的軟骨碎塊，左上可見被包進來的呼吸道上皮", dis=[CR, "Anthracosis", "Diffuse alveolar damage"]),
    dict(id="rp18", must="D43 共筆 n10 p.1 寫明「以下四片會考」（D43 與今年同為張裕煒老師）", dx=CH, note_src="d43n10", img="002-002", p=2,
         note="放大：軟骨基質中散在軟骨細胞，細胞位在陷窩（lacunae）裡", dis=["Anthracosis", CR, "Meconium aspiration"]),
    dict(id="rp19", must="D43 共筆 n10 p.1 寫明「以下四片會考」（D43 與今年同為張裕煒老師）", dx=CR, note_src="d43n10", img="003-004", p=3,
         note="發炎處：細胞很多，幾乎都是發炎細胞（淋巴球、組織球）", dis=[CH, "Anthracosis", "Diffuse alveolar damage"]),
    dict(id="rp20", must="D43 共筆 n10 p.1 寫明「以下四片會考」（D43 與今年同為張裕煒老師）", dx=CR, note_src="d43n10", img="003-005", p=3,
         note="高倍：肺泡中一顆一顆的圓形菌體（共筆：考試看到就選隱球菌）", dis=["Anthracosis", CH, "Meconium aspiration"]),
    dict(id="rp21", must="D43 共筆 n10 p.1 寫明「以下四片會考」（D43 與今年同為張裕煒老師）", dx=SQ, note_src="d43n10", img="004-007", p=4,
         note="中倍：一團團實心腫瘤巢，巢內有急性發炎與壞死細胞，細胞界線清楚", dis=[AD_L, "Small cell carcinoma", "Typical carcinoid tumor"]),
    dict(id="rp22", must="D43 共筆 n10 p.1 寫明「以下四片會考」（D43 與今年同為張裕煒老師）", dx=SQ, note_src="d43n10", img="005-008", p=5,
         note="高倍：細胞核大（和正常比），旁邊肺組織有部分壞死，就是惡性腫瘤", dis=["Large cell carcinoma", AD_L, "Small cell carcinoma"]),

    # ── 腎泌尿：D43 n11（張凱博老師；今年是廖哲琦老師）──
    dict(id="ur18", dx=UC, note_src="d43n11", img="005-008", p=5,
         note="腎盂上皮長出樹枝狀的乳突，上皮層數明顯變多", dis=[PR, CC, "Wilms tumor"]),
    dict(id="ur19", dx=UC, note_src="d43n11", img="005-009", p=5,
         note="放大：上皮細胞層數遠超過 7 層、排列紊亂，核大深染", dis=[CC, ON, PR]),
    dict(id="ur20", dx=UC, note_src="d43n11", img="006-010", p=6,
         note="高倍：腫瘤細胞極性消失、核有異型性，看不到表層的傘細胞", dis=[ON, CC, AMLK]),
    dict(id="ur22", dx=PCA, note_src="d43n11", img="009-016", p=9,
         note="腫瘤區：腺體變小、密集、背靠背擠在一起", dis=["Benign prostatic hyperplasia (BPH)", "Prostatic intraepithelial neoplasia (PIN)", "Chronic prostatitis"]),
    dict(id="ur23", dx=PCA, note_src="d43n11", img="009-017", p=9,
         note="篩網狀（cribriform）的腺體融合在一起，屬於較高的 Gleason pattern", dis=["Prostatic intraepithelial neoplasia (PIN)", "Benign prostatic hyperplasia (BPH)", "Chronic prostatitis"]),
    dict(id="ur24", dx=PCA, note_src="d43n11", img="013-023", p=13,
         note="高倍：小腺體只剩單層腫瘤細胞，基底細胞消失，可見核仁", dis=["Chronic prostatitis", "Benign prostatic hyperplasia (BPH)", "Prostatic intraepithelial neoplasia (PIN)"]),
    dict(id="ur25", dx=PCA, note_src="d43n11", img="014-025", p=14,
         note="中倍：大量小而密集的腫瘤腺體取代正常構造", dis=["Benign prostatic hyperplasia (BPH)", "Chronic prostatitis", "Prostatic intraepithelial neoplasia (PIN)"]),
    dict(id="ur26", dx=PCA, note_src="d43n11", img="015-026", p=15,
         note="中倍：不規則的腫瘤腺體擠成一片，腺體之間幾乎沒有間質", dis=["Prostatic intraepithelial neoplasia (PIN)", "Chronic prostatitis", "Benign prostatic hyperplasia (BPH)"]),
    dict(id="ur28", dx=PR, note_src="d43n11", img="018-032", p=18,
         note="腫瘤呈密集的乳突狀生長，每個乳突中間都有細細的纖維血管核心", dis=[UC, CC, ON]),
    dict(id="ur29", dx=ON, note_src="d43n11", img="020-036", p=20,
         note="細胞質紅色顆粒狀的腫瘤細胞排成巢狀，間質有充血的血管", dis=[CC, "Chromophobe renal cell carcinoma", PR]),
    dict(id="ur30", dx=ON, note_src="d43n11", img="021-037", p=21,
         note="高倍：細胞質紅色顆粒狀像肝細胞，核圓、大小一致、沒有明顯異型", dis=["Chromophobe renal cell carcinoma", CC, AMLK]),
    dict(id="ur31", dx=AMLK, note_src="d43n11", img="023-039", p=23,
         note="右邊是脂肪、左邊是梭形平滑肌，之間夾著厚壁血管", dis=[CC, ON, "Wilms tumor"]),

    # ── 胃腸肝膽：D43 n12（許惠婷老師，和今年同一位）──
    dict(id="gi31", dx=CIR, note_src="d43n12", img="002-003", p=2,
         note="20X：再生結節內的肝細胞，單核或雙核、核仁明顯，看不到 portal triad", dis=[HCC, HCCC, "Hereditary hemochromatosis"]),
    dict(id="gi32", dx=HCCC, note_src="d43n12", img="005-009", p=5,
         note="20X（肝癌區放大）：多角形腫瘤細胞排成厚小樑與偽腺泡", dis=[CIR, "Carcinoid tumor", "Metastatic adenocarcinoma"]),
    dict(id="gi33", dx=HCC, note_src="d43n12", img="006-011", p=6,
         note="高倍：腫瘤細胞像肝細胞、細胞質紅，核大小不一", dis=[CIR, "Carcinoid tumor", "Metastatic adenocarcinoma"]),
    dict(id="gi34", dx=HCC, note_src="d43n12", img="006-012", p=6,
         note="肝細胞排成厚度超過三層的小樑，中間是擴張的竇狀隙", dis=["Carcinoid tumor", CIR, "Hereditary hemochromatosis"]),
    dict(id="gi35", dx=HCC, note_src="d43n12", img="007-014", p=7,
         note="3.5X：被膜包圍的腫瘤，和外圍肝組織分界", dis=[CIR, "Metastatic adenocarcinoma", "Budd-Chiari syndrome"]),
    dict(id="gi36", dx=MUC, note_src="d43n12", img="012-020", p=12,
         note="20X：大片淡染的黏液池中漂著零散的腫瘤細胞", dis=[CA, "Colonic adenoma", "Ischemic bowel disease"]),
    dict(id="gi37", dx=HEM, note_src="d43n12", img="017-027", p=17,
         note="7X：黏膜下大小不一、擴張充血的靜脈（D43 共筆標「不考」，D44 仍列在玻片清單）", dis=[CA, "Colonic adenoma", "Ischemic bowel disease"]),
    dict(id="gi38", dx=HEM, note_src="d43n12", img="019-030", p=19,
         note="10X：擴張的血管內有血栓與機化（D43 共筆標「不考」）", dis=["Ischemic bowel disease", MUC, CA]),
    dict(id="gi39", dx=CA, note_src="d43n12", img="020-032", p=20,
         note="5X：正常大腸黏膜旁邊出現不規則、融合的腫瘤腺體（D43 共筆標「不考」，D44 老師說重要）", dis=[MUC, "Colonic adenoma", HEM]),
    dict(id="gi40", dx=CA, note_src="d43n12", img="021-033", p=21,
         note="13X：腫瘤腺體形狀不規則、往深層侵犯", dis=["Colonic adenoma", MUC, "Ischemic bowel disease"]),
    dict(id="gi41", dx=APP, note_src="d43n12", img="023-037", p=23,
         note="8.3X：闌尾管腔內一隻寄生蟲的橫切面，周圍是淋巴組織", dis=["Acute appendicitis with fecalith and schistosomiasis", "Lymphoid hyperplasia of appendix", "Chronic appendicitis"]),

    # ── 生殖乳房：D43 n13（張慧雯老師，和今年同一位）──
    dict(id="gb21", dx=LEI, note_src="d43n13", img="001-001", p=1,
         note="病灶的邊緣界線清楚，裡面是交錯排列的梭形細胞", dis=["Leiomyosarcoma", CX, "Endometrial adenocarcinoma"]),
    dict(id="gb22", dx=LEI, note_src="d43n13", img="002-005", p=2,
         note="裡面的細胞跟平滑肌一樣，核呈梭狀", dis=["Endometrial adenocarcinoma", "Leiomyosarcoma", GS]),
    dict(id="gb23", dx=CX, note_src="d43n13", img="004-011", p=4,
         note="多角形細胞排成巢狀，核大小變異明顯，像是沒有基底膜", dis=[LEI, "Endometrial adenocarcinoma", "Leiomyosarcoma"]),
    dict(id="gb24", dx=GS, note_src="d43n13", img="005-014", p=5,
         note="紫色部分都是肥大的絨毛，周圍是出血", dis=["Endometrial adenocarcinoma", LEI, CX]),
    dict(id="gb25", dx=IDC, note_src="d43n13", img="006-016", p=6,
         note="原本正常的腺體構造消失，排成巢狀與小樑狀，基底膜被破壞", dis=["Fibroadenoma of breast", "Ductal carcinoma in situ", "Chronic mastitis with duct ectasia"]),
    dict(id="gb26", dx=IDC, note_src="d43n13", img="006-017", p=6,
         note="低倍：右邊是正常組織，深色的是腫瘤", dis=["Ductal carcinoma in situ", "Fibroadenoma of breast", "Chronic mastitis with duct ectasia"]),
    dict(id="gb27", dx=IDC, note_src="d43n13", img="006-018", p=6,
         note="排序亂掉、擠成一團散亂的管狀構造，左邊已經吃進脂肪組織", dis=["Chronic mastitis with duct ectasia", "Fibroadenoma of breast", "Ductal carcinoma in situ"]),
]

# ── 2026-11-19 傍晚加：D44 有考古／洩題／必考的診斷，D43 共筆裡還有乾淨（沒有洩答案的標註）的圖 ──
RLH0 = "Reactive follicular hyperplasia"; FL0 = "Follicular lymphoma"
TER = "Teratoma of ovary"; FA = "Fibroadenoma of breast"
D43 += [
    dict(id="hm64", dx=RLH0, note_src="d43n09", img="010-010", p=10, cand="09_010-010",
         note="1.5X：最外面粉色一層是被膜，下面一圈一圈顏色較淡的是生發中心，集中在外圍皮質", dis=[FL0, "Diffuse large B-cell lymphoma", "Hodgkin lymphoma"]),
    dict(id="hm65", dx=RLH0, note_src="d43n09", img="010-011", p=10, cand="09_010-011",
         note="皮質的濾泡邊界清楚，生發中心大小不一", dis=["Diffuse large B-cell lymphoma", FL0, "Castleman disease"]),
    dict(id="hm66", dx=RLH0, note_src="d43n09", img="011-012", p=11, cand="09_011-012",
         note="10X：生發中心中間，細胞大小形狀不一，有的變長變彎、有的較大且核仁明顯", dis=[FL0, "Hodgkin lymphoma", "Diffuse large B-cell lymphoma"]),
    dict(id="hm67", dx=RLH0, note_src="d43n09", img="012-014", p=12, cand="09_012-014",
         note="淋巴結外圍皮質有一顆顆濾泡，中央較藍的是副皮質（paracortex），B、T 細胞分區清楚", dis=["Castleman disease", FL0, "Diffuse large B-cell lymphoma"]),
    dict(id="hm68", dx=FL0, note_src="d43n09", img="013-015", p=13, cand="09_013-015",
         note="低倍：整顆淋巴結都是濾泡，分布廣泛", dis=[RLH0, "Diffuse large B-cell lymphoma", "Castleman disease"]),
    dict(id="hm69", dx=FL0, note_src="d43n09", img="013-016", p=13, cand="09_013-016",
         note="濾泡大小不一、邊界模糊，殼層與邊緣區不明顯", dis=["Hodgkin lymphoma", RLH0, "Diffuse large B-cell lymphoma"]),
    dict(id="hm70", dx=FL0, note_src="d43n09", img="014-017", p=14, cand="09_014-017",
         note="高倍：生發中心內的細胞型態一致，看不太到吞噬細胞", dis=[RLH0, "Diffuse large B-cell lymphoma", "Hodgkin lymphoma"]),
    dict(id="gi42", dx=CIR, note_src="d43n12", img="001-002", p=1, cand="12_001-002",
         note="全景：肝臟被纖維切成一顆顆大小不一的結節", dis=[HCC, HCCC, "Budd-Chiari syndrome"]),
    dict(id="gi43", dx=CA, note_src="d43n12", img="020-031", p=20, cand="12_020-031",
         note="全圖：大腸壁上一大團腫瘤，往深層侵犯", dis=[MUC, "Colonic adenoma", HEM]),
    dict(id="gi44", dx=CA, note_src="d43n12", img="021-034", p=21, cand="12_021-034",
         note="5X：左上是正常大腸黏膜，旁邊不規則的腫瘤腺體侵犯到肌層", dis=["Colonic adenoma", MUC, "Ischemic bowel disease"]),
    dict(id="gb28", dx=TER, note_src="d43n13", img="003-008", p=3, cand="13_003-008",
         note="低倍：中間有毛囊組織，下面還有脂肪與軟骨，各種人體組織都有", dis=["Serous cystadenoma of ovary", GS, "Epidermoid cyst"]),
    dict(id="gb29", dx=CX, note_src="d43n13", img="004-010", p=4, cand="13_004-010",
         note="低倍：看得到鱗狀上皮、腺體狀結構，中間一團腫瘤", dis=[LEI, "Endometrial adenocarcinoma", GS]),
    dict(id="gb30", dx=IDC, note_src="d43n13", img="005-015", p=5, cand="13_005-015",
         note="低倍：上面是正常乳腺組織，下面是腫瘤病灶", dis=[FA, "Ductal carcinoma in situ", "Chronic mastitis with duct ectasia"]),
    dict(id="gb31", dx=FA, note_src="d43n13", img="007-019", p=7, cand="13_007-019",
         note="低倍：兩顆邊界清楚、幾乎都是纖維化透明組織的腫塊", dis=[IDC, "Chronic mastitis with duct ectasia", "Ductal carcinoma in situ"]),
    dict(id="gb32", dx=FA, note_src="d43n13", img="007-020", p=7, cand="13_007-020",
         note="邊緣可見正常乳腺組織；病灶區纖維密度均勻，不像原本有腺體分布", dis=["Ductal carcinoma in situ", IDC, "Chronic mastitis with duct ectasia"]),
    dict(id="ur32", dx=CC, note_src="d43n11", img="016-028", p=16, cand="11_016-028",
         note="全景：腎臟切片中一塊顏色較淡、和腎實質分界的腫瘤區", dis=[ON, PR, AMLK]),
]

CAS = "Castleman disease"; RLH = "Reactive follicular hyperplasia"; MALT = "Gastric MALT lymphoma"
PLC = "Plasmacytoma"; FL = "Follicular lymphoma"; DL = "Diffuse large B-cell lymphoma"; HL = "Hodgkin lymphoma"
NBM = "Normal bone marrow"; AML = "Acute myeloid leukemia"; ALL = "Acute lymphoblastic leukemia"
CML = "Chronic myeloid leukemia"; CLL = "Chronic lymphocytic leukemia"; ET = "Essential thrombocythemia"
MM = "Multiple myeloma"

# 今年講義 L08（張凱博老師）：一張投影片一題；簡介頁（臨床照片、示意圖）不出題
L08 = [
    dict(id="hm19", dx=CAS, page=6, note="DC01 低倍：一大塊淋巴結，到處都是淋巴濾泡，每顆中間有顏色較淡的小生發中心", dis=[RLH, FL, PLC]),
    dict(id="hm20", dx=CAS, page=7, note="DC01 中倍：生發中心變得很小，外圍深紫色的殼層變得很厚（和受刺激的正常濾泡相反）", dis=[FL, RLH, HL]),
    dict(id="hm21", dx=CAS, page=8, note="DC01：淋巴濾泡之間有很多血管，沒有成片的漿細胞（玻璃樣血管型）", dis=[RLH, PLC, DL]),
    dict(id="hm22", dx=CAS, page=9, note="DC01 高倍：萎縮的生發中心剩淡色細胞與粉紅玻璃樣物質，小淋巴球一層層圍繞成洋蔥皮樣", dis=[HL, RLH, FL]),
    dict(id="hm23", dx=RLH, page=12, note="DC02 低倍：很多有大生發中心的濾泡，形狀大小差異很大，濾泡之間的 T 細胞區還在", dis=[FL, CAS, DL]),
    dict(id="hm24", dx=RLH, page=13, note="DC02 中倍：中間淡色的生發中心、外面深紫色的殼層，裡面點點白色的是巨噬細胞", dis=[CAS, FL, HL]),
    dict(id="hm25", dx=RLH, page=14, note="DC02 高倍：生發中心內吞噬凋亡 B 細胞的易染體巨噬細胞（tingible body macrophage）", dis=[FL, DL, CAS]),
    dict(id="hm26", dx=MALT, page=17, note="DC03 低倍：兩小塊胃黏膜，下面那塊整片都是淋巴球，腺體只剩邊緣幾個", dis=[RLH, DL, PLC]),
    dict(id="hm27", dx=MALT, page=18, note="DC03 中倍：左邊還有胃黏膜上皮與幾個腺體，右邊整片淋巴球，腺體被擠開、取代", dis=[DL, FL, PLC]),
    dict(id="hm28", dx=MALT, page=19, note="DC03 高倍：小到中等的淋巴球排列很密，中間一小團腺體上皮被包圍", dis=[PLC, DL, FL]),
    dict(id="hm29", dx=PLC, page=22, note="DC04 低倍：淋巴結幾乎整顆被同一種細胞取代、顏色很均勻，只剩左緣幾個淋巴濾泡", dis=[DL, CAS, FL]),
    dict(id="hm30", dx=PLC, page=23, note="DC04 中倍：左邊是淋巴濾泡，右邊整片細胞質較多的漿細胞", dis=[MALT, DL, RLH]),
    dict(id="hm31", dx=PLC, page=24, note="DC04 高倍：整片漿細胞，核偏一邊、核旁淡染，核較規則且不大", dis=[DL, MALT, HL]),
    dict(id="hm32", dx=FL, page=27, note="DC05 低倍：整顆淋巴結都是一顆顆結節，從外層到中間都有，靠得很近", dis=[RLH, CAS, DL]),
    dict(id="hm33", dx=FL, page=28, note="DC05 中倍：腫瘤性濾泡一顆緊靠一顆、大小接近，濾泡之間只剩很窄的區域", dis=[RLH, CAS, HL]),
    dict(id="hm34", dx=FL, page=29, note="DC05 高倍：濾泡內多是核不規則有裂痕的中心細胞，少數有核仁的中心母細胞，沒有易染體巨噬細胞", dis=[DL, RLH, MALT]),
    dict(id="hm35", dx=DL, page=33, note="DC06 低倍：完全看不到淋巴濾泡，整片紫色的腫瘤細胞（瀰漫）", dis=[FL, HL, PLC]),
    dict(id="hm36", dx=DL, page=34, note="DC06 中倍：整片大細胞排列很密，直徑約小淋巴球的 4–5 倍", dis=[MALT, FL, HL]),
    dict(id="hm37", dx=DL, page=35, note="DC06 高倍：核大、空泡狀核（vesicular nucleus），核仁明顯", dis=[HL, PLC, FL]),
    dict(id="hm38", dx=HL, page=38, note="DC07 低倍：粉紅色膠原蛋白帶把淋巴結分隔成一顆顆紫色結節（結節硬化型）", dis=[FL, CAS, DL]),
    dict(id="hm39", dx=HL, page=39, note="DC07 中倍：被膠原包圍的結節裡散佈很多白色小圈（腔隙細胞）", dis=[DL, RLH, FL]),
    dict(id="hm40", dx=HL, page=40, note="DC07：大細胞的核摺疊分葉，位在白色空洞（腔隙）裡＝腔隙細胞（lacunar cell）", dis=[DL, PLC, RLH]),
    dict(id="hm41", dx=HL, page=41, note="DC07：小淋巴球與嗜酸性球等反應性細胞，中間有單核、大核仁的單核變異型", dis=[PLC, DL, CAS]),
    dict(id="hm42", dx=NBM, page=45, note="DC08 低倍：粉紅骨小樑之間，白色脂肪與紫色造血細胞大約 1:1", dis=[ET, CLL, AML]),
    dict(id="hm43", dx=NBM, page=46, note="DC08 中倍：細胞大小深淺都不一樣（各系各階段混在一起），可見血竇與巨核細胞", dis=[CML, ET, MM]),
    dict(id="hm44", dx=NBM, page=47, note="DC08 高倍：最大、核分葉的巨核細胞，旁邊成團、核又圓又黑的紅血球前驅細胞", dis=[ET, CML, ALL]),
    dict(id="hm45", dx=AML, page=50, note="DC09 低倍：骨髓充滿紫色細胞，脂肪只剩零星幾顆（hypercellular）", dis=[ALL, CML, NBM]),
    dict(id="hm46", dx=AML, page=51, note="DC09 中倍：骨小樑之間都是母細胞，幾乎看不到正常血球，也找不到巨核細胞", dis=[CLL, ALL, CML]),
    dict(id="hm47", dx=AML, page=52, note="DC09 高倍：母細胞核大、染色質細，可見核仁，周圍一圈淡色細胞質", dis=[ALL, MM, CLL]),
    dict(id="hm48", dx=ALL, page=55, note="DC10 低倍：骨小樑之間充滿細胞，幾乎看不到脂肪", dis=[AML, CML, CLL]),
    dict(id="hm49", dx=ALL, page=56, note="DC10 中倍：整片大小相近的淋巴母細胞取代正常造血", dis=[CLL, AML, MM]),
    dict(id="hm50", dx=ALL, page=57, note="DC10 高倍：細胞質很少、核排列很密、染色質細點狀，核仁小而不明顯", dis=[AML, CLL, NBM]),
    dict(id="hm51", dx=CML, page=60, note="DC11 低倍：脂肪只剩幾個小洞，骨小樑之間充滿細胞", dis=[AML, ET, NBM]),
    dict(id="hm52", dx=CML, page=61, note="DC11 中倍：各成熟階段的顆粒球混在一起、大小深淺不一，巨核細胞增加且常較小", dis=[NBM, AML, ET]),
    dict(id="hm53", dx=CML, page=62, note="DC11 高倍：核有圓形、腎形與馬蹄形（帶狀核嗜中性球），嗜酸性球增加", dis=[ALL, NBM, AML]),
    dict(id="hm54", dx=CLL, page=65, note="DC12 低倍：骨小樑之間幾乎都是小淋巴球，脂肪只剩零星小洞（大片空白是切片裂縫）", dis=[ALL, NBM, MM]),
    dict(id="hm55", dx=CLL, page=66, note="DC12 中倍：充滿大小深淺都差不多的小淋巴球，沒有巨核細胞", dis=[AML, ALL, CML]),
    dict(id="hm56", dx=CLL, page=67, note="DC12 高倍：小淋巴球核圓、深色、細胞質少，每一顆都長得差不多", dis=[ALL, MM, AML]),
    dict(id="hm57", dx=ET, page=70, note="DC13 低倍：脂肪還很多，和正常骨髓差不多，細胞只輕微增加", dis=[NBM, CML, MM]),
    dict(id="hm58", dx=ET, page=71, note="DC13 中倍：粉紅色、特別大的巨核細胞明顯增加，有時好幾顆聚在一起", dis=[CML, NBM, AML]),
    dict(id="hm59", dx=ET, page=72, note="DC13 高倍：一顆約 40 µm 的巨大巨核細胞，核分成好幾葉", dis=[NBM, CML, MM]),
    dict(id="hm60", dx=MM, page=75, note="DC14 低倍：骨小樑之間還有不少脂肪，其中一塊顏色較淡、較均勻", dis=[NBM, ET, CLL]),
    dict(id="hm61", dx=MM, page=76, note="DC14 中倍：左上仍有正常骨髓，下面整片核圓且偏一邊的同一種細胞", dis=[CLL, AML, NBM]),
    dict(id="hm62", dx=MM, page=77, note="DC14 高倍：細胞核偏一邊，部分可見核旁淡染，長成一整片", dis=[ALL, CLL, AML]),
    dict(id="hm63", dx=MM, page=78, note="DC14：脂肪之間一群一群的漿細胞，左下是其他的造血細胞", dis=[NBM, CLL, ET]),
]
