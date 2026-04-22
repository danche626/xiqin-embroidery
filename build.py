#!/usr/bin/env python3
"""从 images/ 文件夹读取图片，生成自包含的 index.html（图片以 base64 内嵌）"""
import base64, json, pathlib

DIR = pathlib.Path(__file__).parent
IMG_DIR = DIR / 'images'

def img_b64(filename):
    return 'data:image/jpeg;base64,' + base64.b64encode((IMG_DIR / filename).read_bytes()).decode()

PATTERNS = [
    dict(file='p01.jpg', name='鸢尾花纹', latin='Iris Pattern',
         desc='鸢尾，古称紫鸢、蝴蝶花，因花瓣形似鸢鸟尾羽而得名。整幅纹样以细腻的线条勾勒出鸢尾花盛开的姿态，花形优雅如蝶翩飞，茎叶挺拔清秀，展现出西秦刺绣对自然植物的精准观察与艺术提炼。',
         symbol='鸢尾在民间寓意爱情与希望，传达真挚纯粹的情感。在西方象征"信息"与"使者"，融入宝鸡刺绣后更添东西方文化交融的意趣，常用于表达对美好情感的祝愿。',
         usage=['服饰绣品','枕套荷包','婚嫁礼品','装饰挂件'],
         style='单株构图，线条简洁流畅，主花居中，叶片修长，整体比例匀称。刺绣针法多用平针、套针，强调花瓣纹理的层次感与叶脉的纤细之美。'),
    dict(file='p02.jpg', name='缠枝宝相花纹', latin='Entangled Treasure Flower',
         desc='宝相花是中国传统装饰纹样中的典型图案，源于佛教莲花，经民间艺人反复提炼而成。此纹以饱满的宝相花为主体，辅以缠绕的枝蔓和花苞果实，构图华美繁复，体现了宝鸡民间对"花开富贵"的美好愿景。',
         symbol='宝相花象征神圣与吉祥，缠枝结构寓意连绵不断、生生不息。花果并现寓意多子多福、五谷丰登、繁荣昌盛，是西秦刺绣中最具传统文化意涵的吉祥纹样之一。',
         usage=['嫁衣刺绣','寿礼绣品','床帏装饰','节庆礼品'],
         style='构图饱满，以圆形宝相花为核心，枝蔓向四方延展，叶片错落有致。整体呈对称或均衡布局，线条繁密而不失章法，体现出民间艺人的高超技艺。'),
    dict(file='p03.jpg', name='百合花纹', latin='Lily Pattern',
         desc='百合花形硕大，花姿优雅，多朵簇生于同一茎秆，层次丰富，颇具视觉张力。此纹以写实手法描绘百合，花瓣舒展，雄蕊清晰，叶片纤细，展现了西秦刺绣师对自然花卉的细腻观察与艺术再现能力。',
         symbol='百合取"百年好合"之谐音，寓意婚姻美满、百年偕老。百合花洁白素雅，象征纯洁无瑕、吉祥如意，常见于婚嫁绣品与祝寿礼物中，寄托了人们对幸福生活的美好期盼。',
         usage=['婚嫁绣品','节庆装饰','闺房绣件','礼仪服饰'],
         style='多朵百合聚拢成组，花头朝向各异，疏密得当。线条圆润流畅，花瓣质感细腻，整体构图呈竖向延伸，适合用于衣领、袖口等竖向装饰带。'),
    dict(file='p04.jpg', name='瓜蔓卷草纹', latin='Gourd Vine Scroll',
         desc='此纹以两只圆润饱满的葫芦为主体，枝蔓盘曲蜿蜒，辅以橡叶、卷草和小花点缀，整体构图生动活泼，充满生命力。瓜果圆鼓鼓的造型极具民间趣味，是宝鸡地区广为流传的传统纹样。',
         symbol='瓜蔓绵长、结实累累，寓意子孙绵延、多子多福。葫芦谐音"福禄"，象征福气与禄位双至。卷草纹连绵不断，代表生命的延续与旺盛，整体表达了民间对繁衍生息的热切祝愿。',
         usage=['儿童服饰','门帘绣品','民俗摆件','节庆礼品'],
         style='对角构图，两只瓜果大小呼应，卷草向四角延伸，形成动感的视觉流动。线条粗细对比明显，瓜体圆润粗犷，枝蔓纤细蜿蜒，刚柔并济，民间气息浓郁。'),
    dict(file='p05.jpg', name='宝相花纹', latin='Treasure Flower',
         desc='此件宝相花纹为单株形式，花瓣层叠如莲，花蕾高挺，叶片宽大，整体造型介于莲花与牡丹之间，具有明显的佛教艺术风格。线条纤细，内部装饰细节丰富，体现出刺绣纹样稿的精致工艺水准。',
         symbol='宝相花源于佛教圣花，经历代工匠的艺术化处理，成为融合多种花卉特征的理想化神圣之花，象征清净庄严、吉祥如意与精神升华，在宗教礼仪绣品中尤为常见。',
         usage=['宗教礼仪绣品','寺庙装饰','供奉绣件','传统礼服'],
         style='单花构图，正面展示，花瓣对称分布，层层叠叠，中心花蕊清晰可见。叶片在花朵两侧展开，线条流畅有力，装饰性强，具有明显的程式化特征。'),
    dict(file='p06.jpg', name='牡丹缠枝纹', latin='Peony Entangled Branch',
         desc='牡丹花形硕大，层层花瓣层次分明，枝蔓蜿蜒伸展，辅以小花苞与叶片，整体构图丰盛华美。此纹以写实手法描绘盛开牡丹，花心细节精致，与卷曲枝条形成优美的视觉节奏，是宝鸡刺绣的经典传统纹样。',
         symbol='牡丹自古被誉为"花中之王"，象征富贵、繁荣与尊贵。缠枝牡丹纹增添了连绵不断的吉祥寓意，寄托了"富贵绵长、荣华永续"的美好愿景，深受民间喜爱。',
         usage=['嫁衣主纹','喜庆绣品','官宦服饰','节庆壁挂'],
         style='以盛开牡丹为视觉焦点，花朵居上方，枝蔓向下展开，构图呈三角形稳定结构。大花、小花苞层次分明，叶片舒展有序，体现出民间"花开富贵"的审美追求。'),
    dict(file='p07.jpg', name='木槿花纹', latin='Hibiscus Pattern',
         desc='木槿枝条细长，节处明显，花朵五瓣张开，花心清晰，大小花朵错落于枝条之上，叶片疏密有致。此纹线条简洁自然，写实性强，展现了西秦绣师对乡间常见植物的深厚情感与精准刻画能力。',
         symbol='木槿花朝开暮落却日日更新，象征生命的顽强与坚韧不拔的精神。在民间亦寓意家业兴旺、生生不息，因其在关中地区极为常见，承载了浓厚的乡土情感与日常生活美学。',
         usage=['日常服饰','床品绣件','民俗挂件','枕头荷包'],
         style='竖向构图，枝条为主轴，花朵自然生长其上，不作刻意对称处理。整体布局疏朗清秀，体现出民间刺绣朴实自然的审美风格。'),
    dict(file='p08.jpg', name='菊花展翅纹', latin='Chrysanthemum Wing',
         desc='此纹以怒放的菊花为核心，左右两侧各展开繁复的卷草纹，整体造型如大鸟展翅，气势恢宏。菊花纹理精细，花瓣层叠；卷草纹曲折有致，末端翻卷如云，整体呈现出强烈的对称美感与装饰张力。',
         symbol='菊花历来象征高洁品格与长寿延年，有"寿客"之美称。展翅造型象征高远志向与自由翱翔。卷草纹寓意生命旺盛、绵延不绝，整体表达了"高洁长寿、展翅腾飞"的吉祥寓意。',
         usage=['寿礼绣品','节庆挂饰','服饰背纹','屏风装饰'],
         style='严格轴对称构图，菊花居中，卷草左右展开，下方垂落穗状装饰。横向构图气势开阔，线条精密繁复，适合大幅绣品，是西秦刺绣中难度较高的纹样之一。'),
    dict(file='p09.jpg', name='莲花如意纹', latin='Lotus Ruyi Pattern',
         desc='莲花居中绽放，花瓣层次分明，下方以如意头装饰，左右各伸展出对称的卷草与云纹，整体如祥云托举莲台。构图精巧，兼具宗教庄严感与民间吉祥气息，是西秦刺绣中极具代表性的传统纹样。',
         symbol='莲花出淤泥而不染，象征纯洁高尚与精神境界的升华。如意象征万事如意、诸事顺遂。二者结合寓意"清净如意、莲开吉祥"，承载着深厚的精神寄托。',
         usage=['宗教供奉绣品','祈福礼品','寿礼装饰','传统配饰'],
         style='纵向中轴对称，莲花居中偏上，如意头居中偏下，两侧卷草对称展开。整体比例协调，线条纤细富有弹性，装饰层次丰富，体现出设计者较高的艺术修养。'),
    dict(file='p10.jpg', name='牡丹卷草纹', latin='Peony Scroll Pattern',
         desc='此纹以横向展开为主要构图形式，牡丹花居中，左右各向外延伸出流畅的卷草纹，末端如云气翻卷。牡丹花型圆润饱满，花心精细；卷草纹柔和舒展，整体犹如一幅横批纹样，庄重而不失灵动。',
         symbol='横向展开的牡丹卷草纹象征富贵绵长、吉庆有余，舒展的构图形式寓意豁达大度与胸怀宽广。在民间常用于横向装饰带，是婚嫁、寿庆等重要场合的必备纹样。',
         usage=['衣裾装饰带','床帏绣品','礼仪绶带','嫁衣腰饰'],
         style='横向构图，左右严格对称，中间主花，两侧卷草向外舒展，整体呈"S"形流动节奏。线条优雅流畅，兼具平稳与动感，体现了西秦刺绣横向纹样的成熟设计语言。'),
    dict(file='p11.jpg', name='梅花枝纹', latin='Plum Blossom Branch',
         desc='梅枝遒劲挺拔，花蕾与盛花并现，花瓣五瓣展开，花蕊清晰可见，叶芽点缀其间。此纹以写实手法描绘早春梅花，线条简洁有力，既有自然的生动之感，又具备工艺纹样的装饰规律，是典型的写实与装饰并重的风格。',
         symbol='梅花凌寒独开、迎雪绽放，自古是坚强不屈、高洁品格的象征，与松、竹并称"岁寒三友"。在宝鸡民间寄托了对坚毅精神与清雅气质的追求，也常表达"梅开五福"的吉祥祝愿。',
         usage=['文人服饰','节庆礼品','书斋装饰','冬季绣品'],
         style='竖向枝条为骨架，花朵自然分布，有开有合，层次自然。线条简洁明快，以疏朗清秀见长，体现出文人审美趣味与民间刺绣技艺的融合。'),
    dict(file='p12.jpg', name='素花枝纹', latin='Simple Flower Branch',
         desc='此纹以极简笔墨描绘两朵娇小的五瓣花依枝而生，花心细腻，叶片修长，枝条柔曲自然，整体如一幅淡雅的水墨小品。构图疏朗，留白充足，线条轻盈灵动，是西秦刺绣中格调最为清雅的植物纹样之一。',
         symbol='素花枝纹以清淡雅致的风格，寓意淡泊宁静、清雅脱俗的生活志趣。小花依枝而生，象征温柔依附与质朴情感，体现了陕西民间女性对生活美学的独特理解与精神寄托。',
         usage=['日常便服','香囊荷包','闺房绣件','文创纪念品'],
         style='对角斜向构图，枝条呈弧形延伸，两朵小花一上一下，疏密有致。线条轻柔，不作繁复点缀，以简胜繁，体现了"少即是多"的东方审美哲学。'),
]

def build_js_data():
    lines = ['const cats=[']
    lines.append("{name:'植物纹样',patterns:[")
    for p in PATTERNS:
        b64 = img_b64(p['file'])
        usage_js = ','.join(f"'{u}'" for u in p['usage'])
        lines.append(f"{{file:'{b64}',")
        lines.append(f"name:'{p['name']}',latin:'{p['latin']}',")
        lines.append(f"desc:'{p['desc']}',")
        lines.append(f"symbol:'{p['symbol']}',")
        lines.append(f"usage:[{usage_js}],")
        lines.append(f"style:'{p['style']}'}},")
    lines.append(']},')
    for cat in ['动物纹样','人物纹样','几何文字纹样','吉祥组合纹样']:
        lines.append(f"{{name:'{cat}',patterns:[]}},")
    lines.append('];')
    return '\n'.join(lines)

CSS = """*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#1a0a00;--red:#8B1A1A;--gold:#9B7B2E;--paper:#FAF6EE;--paper2:#F3EDE1;--border:#C4A882}
body{font-family:'STSong','SimSun','Source Han Serif CN',serif;background:var(--paper);color:var(--ink);height:100vh;display:flex;flex-direction:column;overflow:hidden}
header{background:var(--ink);color:var(--paper);text-align:center;padding:14px 16px;border-bottom:3px solid var(--gold)}
header h1{font-size:1.6rem;letter-spacing:.3em;color:var(--gold)}
header p{font-size:.7rem;letter-spacing:.2em;color:#C4A882;margin-top:3px}
.main{display:flex;flex:1;overflow:hidden}
.sidebar{width:210px;background:var(--ink);border-right:2px solid var(--gold);overflow-y:auto;flex-shrink:0;padding:16px 0;display:flex;flex-direction:column}
.sidebar-title{text-align:center;color:var(--gold);font-size:.65rem;letter-spacing:.3em;padding:0 16px 14px;border-bottom:1px solid #3a2a1a;margin-bottom:8px}
.category-item{display:flex;align-items:center;padding:14px 18px;cursor:pointer;transition:all .3s;border-left:3px solid transparent}
.category-item:hover{background:rgba(255,255,255,.05)}
.category-item.active{border-left-color:var(--gold);background:rgba(155,123,46,.15)}
.cat-num{font-size:.6rem;color:var(--gold);margin-right:10px;opacity:.8}
.cat-name{color:#E8D5B0;font-size:.85rem;letter-spacing:.1em;flex:1}
.cat-count{font-size:.6rem;color:var(--gold);background:rgba(155,123,46,.2);padding:2px 7px;border-radius:10px}
.category-item.active .cat-name{color:var(--gold)}
.coming-soon{font-size:.5rem;color:#6a5a3a;padding:2px 5px;border:1px solid #3a2a1a;border-radius:3px}
.qr-btn{margin:auto 14px 10px;background:none;border:1px solid var(--gold);color:var(--gold);padding:10px;cursor:pointer;font-family:inherit;font-size:.7rem;letter-spacing:.2em;transition:all .3s}
.qr-btn:hover{background:rgba(155,123,46,.2)}
.content{flex:1;overflow:hidden;position:relative}
.gallery-view{height:100%;display:flex;flex-direction:column}
.gallery-header{padding:16px 28px 12px;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between}
.gallery-header h2{font-size:1.2rem;letter-spacing:.2em;color:var(--red)}
.gallery-header .sub{font-size:.7rem;color:#999;margin-top:2px;letter-spacing:.08em}
.nav-arrows{display:flex;gap:8px}
.nav-btn{width:36px;height:36px;border:1px solid var(--border);background:none;cursor:pointer;font-size:1.1rem;color:var(--ink);transition:all .3s;display:flex;align-items:center;justify-content:center}
.nav-btn:hover:not(:disabled){background:var(--ink);color:var(--paper);border-color:var(--ink)}
.nav-btn:disabled{opacity:.25;cursor:default}
.patterns-grid{flex:1;overflow-y:auto;padding:24px 28px;display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:18px;align-content:start}
.pattern-card{cursor:pointer;border:1px solid #D4C0A0;background:#fff;transition:all .3s;overflow:hidden;position:relative}
.pattern-card:hover{border-color:var(--red);box-shadow:0 4px 20px rgba(139,26,26,.12);transform:translateY(-2px)}
.pattern-card:hover .card-overlay{opacity:1}
.card-img{width:100%;aspect-ratio:1;object-fit:cover;display:block;background:#F8F5F0}
.card-info{padding:8px 10px;border-top:1px solid #EDE0CC}
.card-name{font-size:.85rem;letter-spacing:.08em}
.card-sub{font-size:.6rem;color:#aaa;margin-top:1px}
.card-overlay{position:absolute;inset:0;background:rgba(139,26,26,.06);opacity:0;transition:opacity .3s;display:flex;align-items:center;justify-content:center;pointer-events:none}
.view-icon{background:var(--red);color:#fff;padding:7px 14px;font-size:.7rem;letter-spacing:.2em}
.empty-state{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;color:#B0A090;grid-column:1/-1}
.empty-state .icon{font-size:2.5rem;margin-bottom:14px;opacity:.35}
.empty-state p{font-size:.95rem;letter-spacing:.3em}
.empty-state .s{font-size:.7rem;margin-top:6px;opacity:.6;letter-spacing:.1em}
.detail-view{height:100%;display:none;flex-direction:column}
.detail-view.active{display:flex}
.detail-header{padding:12px 20px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:12px}
.back-btn{background:none;border:1px solid var(--border);padding:5px 14px;cursor:pointer;font-family:inherit;font-size:.75rem;letter-spacing:.08em;color:var(--ink);transition:all .3s}
.back-btn:hover{background:var(--ink);color:var(--paper)}
.detail-nav{display:flex;gap:6px;margin-left:auto}
.detail-body{flex:1;display:flex;overflow:hidden}
.detail-img-panel{width:45%;background:#F0EBE2;display:flex;align-items:center;justify-content:center;padding:24px;border-right:1px solid var(--border)}
.detail-img{max-width:100%;max-height:100%;object-fit:contain;box-shadow:0 6px 28px rgba(0,0,0,.1)}
.detail-info-panel{flex:1;overflow-y:auto;padding:32px 36px}
.detail-cat-tag{display:inline-block;font-size:.6rem;letter-spacing:.2em;color:var(--red);border:1px solid var(--red);padding:2px 9px;margin-bottom:14px}
.detail-title{font-size:1.8rem;letter-spacing:.3em;margin-bottom:6px;line-height:1.3}
.detail-subtitle{font-size:.8rem;color:#999;letter-spacing:.12em;margin-bottom:20px;padding-bottom:20px;border-bottom:1px solid var(--border)}
.info-block{margin-bottom:22px}
.info-label{font-size:.65rem;letter-spacing:.25em;color:var(--gold);margin-bottom:7px;display:flex;align-items:center;gap:8px}
.info-label::after{content:'';flex:1;height:1px;background:#E0D0B8}
.info-text{font-size:.85rem;line-height:1.9;color:#3a2a1a;letter-spacing:.04em}
.info-tags{display:flex;flex-wrap:wrap;gap:7px}
.tag{font-size:.65rem;padding:3px 10px;background:var(--paper2);border:1px solid var(--border);color:#5a4a2a;letter-spacing:.08em}
.qr-modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,.7);z-index:100;align-items:center;justify-content:center}
.qr-modal.active{display:flex}
.qr-box{background:var(--paper);padding:36px;text-align:center;max-width:340px;width:90%;border:2px solid var(--gold)}
.qr-box h3{font-size:1rem;letter-spacing:.3em;margin-bottom:4px}
.qr-box>p{font-size:.65rem;color:#888;letter-spacing:.1em;margin-bottom:20px}
#qrcode{display:flex;justify-content:center;margin-bottom:16px}
.qr-url{font-size:.6rem;color:#999;word-break:break-all;background:var(--paper2);padding:7px;margin-bottom:16px}
.qr-close{background:var(--ink);color:var(--paper);border:none;padding:9px 28px;cursor:pointer;font-family:inherit;font-size:.75rem;letter-spacing:.2em}
.qr-close:hover{opacity:.85}
::-webkit-scrollbar{width:4px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:2px}
@media(max-width:768px){
  .sidebar{width:60px;padding:10px 0}
  .sidebar-title,.cat-count,.coming-soon,.cat-num{display:none}
  .cat-name{font-size:.65rem;writing-mode:vertical-rl;text-align:center;letter-spacing:.15em}
  .category-item{padding:14px 0;justify-content:center}
  .qr-btn{font-size:0;padding:8px;margin:auto 6px 6px}
  .qr-btn::before{content:'QR';font-size:.6rem}
  .detail-body{flex-direction:column}
  .detail-img-panel{width:100%;height:40%;border-right:none;border-bottom:1px solid var(--border)}
  .detail-info-panel{padding:20px}
  .detail-title{font-size:1.3rem}
  .patterns-grid{grid-template-columns:repeat(auto-fill,minmax(130px,1fr));padding:16px;gap:12px}
}"""

BODY_HTML = """<header>
  <h1>西秦刺绣 · 宝鸡刺绣</h1>
  <p>纹样图谱 · 非物质文化遗产数字展示</p>
</header>
<div class="main">
  <aside class="sidebar">
    <div class="sidebar-title">纹 样 分 类</div>
    <div class="category-item active" onclick="selectCat(0)">
      <span class="cat-num">壹</span><span class="cat-name">植物纹样</span><span class="cat-count">12</span>
    </div>
    <div class="category-item" onclick="selectCat(1)">
      <span class="cat-num">贰</span><span class="cat-name">动物纹样</span><span class="coming-soon">即将更新</span>
    </div>
    <div class="category-item" onclick="selectCat(2)">
      <span class="cat-num">叁</span><span class="cat-name">人物纹样</span><span class="coming-soon">即将更新</span>
    </div>
    <div class="category-item" onclick="selectCat(3)">
      <span class="cat-num">肆</span><span class="cat-name">几何文字纹样</span><span class="coming-soon">即将更新</span>
    </div>
    <div class="category-item" onclick="selectCat(4)">
      <span class="cat-num">伍</span><span class="cat-name">吉祥组合纹样</span><span class="coming-soon">即将更新</span>
    </div>
    <button class="qr-btn" onclick="showQR()">扫码分享 · 二维码</button>
  </aside>
  <div class="content">
    <div class="gallery-view" id="galleryView">
      <div class="gallery-header">
        <div>
          <h2 id="gTitle">植物纹样</h2>
          <div class="sub" id="gSub">共 12 个纹样 · 西秦刺绣第一系列</div>
        </div>
        <div class="nav-arrows">
          <button class="nav-btn" id="prevP" disabled onclick="flipPage(-1)">&#9664;</button>
          <button class="nav-btn" id="nextP" disabled onclick="flipPage(1)">&#9654;</button>
        </div>
      </div>
      <div class="patterns-grid" id="grid"></div>
    </div>
    <div class="detail-view" id="detailView">
      <div class="detail-header">
        <button class="back-btn" onclick="goBack()">&#8592; 返回列表</button>
        <div class="detail-nav">
          <button class="nav-btn" id="dPrev" onclick="detailNav(-1)">&#9664;</button>
          <button class="nav-btn" id="dNext" onclick="detailNav(1)">&#9654;</button>
        </div>
      </div>
      <div class="detail-body">
        <div class="detail-img-panel"><img id="dImg" class="detail-img" src="" alt=""></div>
        <div class="detail-info-panel">
          <div class="detail-cat-tag" id="dCat"></div>
          <div class="detail-title" id="dTitle"></div>
          <div class="detail-subtitle" id="dSub"></div>
          <div class="info-block"><div class="info-label">纹样简介</div><div class="info-text" id="dDesc"></div></div>
          <div class="info-block"><div class="info-label">寓意象征</div><div class="info-text" id="dSymbol"></div></div>
          <div class="info-block"><div class="info-label">常见用途</div><div class="info-tags" id="dUsage"></div></div>
          <div class="info-block"><div class="info-label">构图特点</div><div class="info-text" id="dStyle"></div></div>
        </div>
      </div>
    </div>
  </div>
</div>
<div class="qr-modal" id="qrModal" onclick="if(event.target===this)this.classList.remove('active')">
  <div class="qr-box">
    <h3>西秦刺绣纹样图谱</h3>
    <p>扫描二维码，随时查阅纹样详情</p>
    <div id="qrcode"></div>
    <div class="qr-url" id="qrUrl"></div>
    <button class="qr-close" onclick="document.getElementById('qrModal').classList.remove('active')">关 闭</button>
  </div>
</div>"""

APP_JS = """
const seriesName=['第一','第二','第三','第四','第五'];
let curCat=0,curIdx=-1,page=0;
const PER=12;

function selectCat(i){
  curCat=i;
  document.querySelectorAll('.category-item').forEach((el,j)=>el.classList.toggle('active',j===i));
  page=0;goBack();renderGrid();
}

function renderGrid(){
  const c=cats[curCat],g=document.getElementById('grid');
  document.getElementById('gTitle').textContent=c.name;
  if(!c.patterns.length){
    g.innerHTML='<div class="empty-state"><div class="icon">&#9671;</div><p>敬 请 期 待</p><p class="s">此系列纹样正在整理中</p></div>';
    document.getElementById('gSub').textContent='即将更新';
    document.getElementById('prevP').disabled=document.getElementById('nextP').disabled=true;
    return;
  }
  const total=c.patterns.length,pages=Math.ceil(total/PER),start=page*PER,items=c.patterns.slice(start,start+PER);
  document.getElementById('gSub').textContent=`共 ${total} 个纹样 · 西秦刺绣${seriesName[curCat]}系列`;
  document.getElementById('prevP').disabled=page===0;
  document.getElementById('nextP').disabled=page>=pages-1;
  g.innerHTML=items.map((p,i)=>`
    <div class="pattern-card" onclick="openDetail(${start+i})">
      <img class="card-img" src="${p.file}" alt="${p.name}" loading="lazy">
      <div class="card-overlay"><div class="view-icon">查看详情</div></div>
      <div class="card-info"><div class="card-name">${p.name}</div><div class="card-sub">${p.latin}</div></div>
    </div>`).join('');
}

function flipPage(d){page+=d;renderGrid()}

function openDetail(i){
  curIdx=i;
  const p=cats[curCat].patterns[i],t=cats[curCat].patterns.length;
  document.getElementById('dImg').src=p.file;
  document.getElementById('dImg').alt=p.name;
  document.getElementById('dCat').textContent=cats[curCat].name;
  document.getElementById('dTitle').textContent=p.name;
  document.getElementById('dSub').textContent=p.latin+' · 西秦刺绣 · 宝鸡非遗';
  document.getElementById('dDesc').textContent=p.desc;
  document.getElementById('dSymbol').textContent=p.symbol;
  document.getElementById('dStyle').textContent=p.style;
  document.getElementById('dUsage').innerHTML=p.usage.map(u=>`<span class="tag">${u}</span>`).join('');
  document.getElementById('dPrev').disabled=i===0;
  document.getElementById('dNext').disabled=i===t-1;
  document.getElementById('galleryView').style.display='none';
  document.getElementById('detailView').classList.add('active');
}

function detailNav(d){const n=curIdx+d;if(n>=0&&n<cats[curCat].patterns.length)openDetail(n)}

function goBack(){
  document.getElementById('detailView').classList.remove('active');
  document.getElementById('galleryView').style.display='';
  curIdx=-1;
}

function showQR(){
  const url=window.location.href;
  document.getElementById('qrUrl').textContent=url;
  const el=document.getElementById('qrcode');
  el.innerHTML='';
  if(typeof QRCode!=='undefined'){
    new QRCode(el,{text:url,width:180,height:180,colorDark:'#1a0a00',colorLight:'#FAF6EE',correctLevel:QRCode.CorrectLevel.M});
  }else{
    el.innerHTML='<p style="color:#999;font-size:.75rem">QR库加载失败，请联网后重试</p>';
  }
  document.getElementById('qrModal').classList.add('active');
}

document.addEventListener('keydown',e=>{
  if(curIdx>=0){
    if(e.key==='ArrowLeft')detailNav(-1);
    if(e.key==='ArrowRight')detailNav(1);
    if(e.key==='Escape')goBack();
  }
});

renderGrid();
"""

def build():
    js_data = build_js_data()
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>西秦刺绣 · 宝鸡刺绣纹样图谱</title>
<meta name="description" content="西秦刺绣纹样图谱 · 宝鸡非物质文化遗产数字展示，收录植物纹样、动物纹样等传统刺绣纹样。">
<meta property="og:title" content="西秦刺绣 · 宝鸡刺绣纹样图谱">
<meta property="og:description" content="非物质文化遗产数字展示，收录西秦刺绣传统纹样图谱。">
<meta property="og:type" content="website">
<style>
{CSS}
</style>
</head>
<body>
{BODY_HTML}
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script>
{js_data}
{APP_JS}
</script>
</body>
</html>"""

    out = DIR / 'index.html'
    out.write_text(html, encoding='utf-8')
    size_kb = out.stat().st_size / 1024
    print(f'已生成 index.html ({size_kb:.0f} KB)')
    print(f'包含 {len(PATTERNS)} 张内嵌图片')

if __name__ == '__main__':
    build()
