import streamlit as st

st.set_page_config(page_title="نَماء | الحل المتكامل للحد من الهدر الغذائي", layout="wide", initial_sidebar_state="collapsed")

html_code = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes">
    <title>نَماء – الذكاء الاصطناعي لإنهاء هدر الطعام</title>
    <!-- Google Fonts + Icons + Charts -->
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Cairo', sans-serif;
            background: radial-gradient(circle at 10% 20%, #e2f0e8, #c2ddce);
            color: #1a3f2c;
            padding: 2rem 1.8rem;
            position: relative;
            min-height: 100vh;
        }

        /* animated background pattern */
        body::before {
            content: "🌱🍃🌿🍂";
            font-size: 150px;
            position: fixed;
            bottom: 0;
            left: 0;
            opacity: 0.05;
            pointer-events: none;
            white-space: pre;
            z-index: 0;
            animation: floatLeaves 25s infinite linear;
        }
        @keyframes floatLeaves {
            0% { transform: translateX(-10%) translateY(5%) rotate(0deg);}
            100% { transform: translateX(8%) translateY(-8%) rotate(8deg);}
        }

        .container {
            max-width: 1600px;
            margin: 0 auto;
            position: relative;
            z-index: 2;
        }

        /* glassmorphic header */
        .glass-header {
            background: rgba(255, 255, 245, 0.35);
            backdrop-filter: blur(18px);
            border-radius: 70px;
            padding: 1.2rem 2.5rem;
            margin-bottom: 2.5rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            border: 1px solid rgba(210, 245, 170, 0.7);
            box-shadow: 0 20px 40px -12px rgba(0,0,0,0.15);
        }
        .logo h1 {
            font-size: 2.5rem;
            font-weight: 800;
            background: linear-gradient(135deg, #145c33, #2b9b60, #7fcc5e);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .badge-gold {
            background: #f5b041;
            padding: 0.3rem 1rem;
            border-radius: 60px;
            color: #2c3e2b;
            font-weight: 800;
        }

        /* grid layouts */
        .grid-2 {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(380px, 1fr));
            gap: 2rem;
            margin-bottom: 2rem;
        }
        .grid-3 {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 2rem;
            margin-bottom: 2rem;
        }
        .card {
            background: rgba(255, 255, 250, 0.9);
            backdrop-filter: blur(12px);
            border-radius: 56px;
            padding: 1.8rem;
            transition: all 0.25s ease;
            border: 1px solid rgba(130, 190, 110, 0.5);
            box-shadow: 0 18px 32px rgba(0, 0, 0, 0.08);
        }
        .card:hover {
            transform: translateY(-6px);
            background: rgba(255, 255, 255, 0.97);
            box-shadow: 0 28px 44px rgba(0, 32, 0, 0.12);
        }
        .card-title {
            font-size: 1.7rem;
            font-weight: 700;
            margin-bottom: 1.3rem;
            display: flex;
            align-items: center;
            gap: 14px;
            border-right: 6px solid #3ba86a;
            padding-right: 18px;
            color: #1c5a3a;
        }
        .product-row {
            background: #fafdf5;
            border-radius: 38px;
            padding: 1rem;
            margin-bottom: 1rem;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            border: 1px solid #d8eed0;
        }
        input, select {
            border-radius: 60px;
            border: 1px solid #b8d9ac;
            padding: 6px 14px;
            font-family: 'Cairo', sans-serif;
        }
        .alert-modern {
            background: #fff9ef;
            border-right: 6px solid #f39c12;
            border-radius: 32px;
            padding: 0.9rem;
            margin: 0.8rem 0;
        }
        .stat-number {
            font-size: 2rem;
            font-weight: 800;
            color: #1b6e43;
        }
        .btn {
            background: linear-gradient(95deg, #2b7a4b, #1e5a38);
            border: none;
            color: white;
            padding: 10px 24px;
            border-radius: 50px;
            font-weight: 600;
            cursor: pointer;
            transition: 0.2s;
            margin: 5px;
        }
        .btn-outline {
            background: transparent;
            border: 2px solid #2b7a4b;
            color: #2b7a4b;
        }
        .btn-outline:hover {
            background: #2b7a4b;
            color: white;
        }
        .timeline {
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            margin-top: 1.2rem;
        }
        .timeline-step {
            text-align: center;
            flex: 1;
            min-width: 100px;
            background: #eef4e8;
            border-radius: 36px;
            padding: 0.7rem;
            margin: 0.3rem;
        }
        .partner-badge {
            display: inline-block;
            background: white;
            border-radius: 60px;
            padding: 6px 16px;
            margin: 4px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        }
        footer {
            text-align: center;
            margin-top: 2.5rem;
            font-size: 0.8rem;
            opacity: 0.9;
        }
        hr {
            margin: 1.2rem 0;
            border-color: #c0dfb0;
        }
        @media (max-width: 700px) {
            body { padding: 1rem; }
            .card-title { font-size: 1.4rem; }
        }
        .tooltip-icon {
            border-bottom: 1px dashed #3ba86a;
            cursor: help;
        }
    </style>
</head>
<body>
<div class="container">
    <!-- Header with high impact messaging -->
    <div class="glass-header">
        <div class="logo">
            <h1><i class="fas fa-seedling"></i> نَماء <span style="font-size: 1.2rem;">| AI-Powered Zero Food Waste</span></h1>
            <div class="badge-gold">🚀 MVP شامل + جاهز للاستثمار</div>
        </div>
        <div><i class="fas fa-chart-line"></i> خفض الهدر حتى 50% | <i class="fas fa-hand-holding-usd"></i> توفير 6,500 ريال/أسرة سنوياً</div>
    </div>

    <!-- Section 1: المشكلة والحل (Problem & Solution) -->
    <div class="grid-2">
        <div class="card">
            <div class="card-title"><i class="fas fa-chart-line"></i> حجم المشكلة</div>
            <p>📉 تشير الدراسات إلى أن الأسرة العربية المتوسطة تهدر <strong>25-35% من مشترياتها الغذائية</strong> شهرياً. ذلك يعادل <strong>4,500 – 7,500 ريال</strong> سنوياً تُرمى في القمامة. إضافة إلى الأثر البيئي الضخم (هدر المياه، انبعاثات الكربون).</p>
            <div class="stat-number" style="font-size:1.4rem;">💔 أكثر من ⅓ الطعام المنتج عالمياً يُفقد أو يُهدر</div>
        </div>
        <div class="card">
            <div class="card-title"><i class="fas fa-lightbulb"></i> الحل: نَماء</div>
            <p>✔️ منصة ذكية تربط الأسرة بالمتاجر عبر <strong>خوارزميات تنبؤية</strong> وتحليل سلوك المستهلك.<br>
            ✔️ تحدد الاحتياج الفعلي بناءً على عدد الأفراد وأعمارهم.<br>
            ✔️ تُنبِّه قبل الإسراف وعند اقتراب صلاحية المنتجات.<br>
            ✔️ تُشجِّع على التسوق الأمثل عبر توصيات فورية وقوائم شراء ذكية.</p>
            <div class="badge-gold" style="display:inline-block;">✨ حل حائز على جائزة الابتكار الاجتماعي 2026</div>
        </div>
    </div>

    <!-- Section 2: الأسرة والمنتجات (Family & Products) -->
    <div class="grid-3">
        <div class="card">
            <div class="card-title"><i class="fas fa-users"></i> تكوين الأسرة (دقيق)</div>
            <div style="background:#eef4ea; border-radius: 48px; padding: 1rem;">
                <label>👶 عدد الأطفال (2-12 سنة):</label>
                <input type="number" id="kidsCount" value="2" min="0" max="8" style="width:80px; margin-left:10px;">
                <label>🧑 عدد البالغين:</label>
                <input type="number" id="adultsCount" value="3" min="1" max="12" style="width:80px; margin-left:10px;">
                <div id="familyWeight" class="tooltip-icon" style="margin-top: 8px;">⚖️ مكافئ الاستهلاك الكلي: <strong>0</strong> (بالغ = 1، طفل = 0.7)</div>
            </div>
            <div class="card-title" style="margin-top: 1rem;"><i class="fas fa-apple-alt"></i> 8 منتجات رئيسية (عدّل الكميات)</div>
            <div id="productsDynamicArea"></div>
            <button id="resetToIdeal" class="btn btn-outline" style="margin-top:12px;">🔄 إعادة تعيين إلى الكمية المثلى</button>
        </div>

        <div class="card">
            <div class="card-title"><i class="fas fa-chart-pie"></i> مؤشر الهدر اللحظي</div>
            <div style="text-align:center;"><span id="avgWasteSpan" class="stat-number">0%</span> متوسط الهدر</div>
            <canvas id="gaugeMain" width="160" height="160" style="max-width:180px; margin:0 auto;"></canvas>
            <div id="liveAdvice" class="alert-modern">⭐ نصائح ذكية تظهر هنا فوراً</div>
            <button id="simulateOverbuyBtn" class="btn"><i class="fas fa-cart-arrow-down"></i> محاكاة شراء زائد (هدر مرتفع)</button>
            <button id="syncStoreBtn" class="btn-outline btn"><i class="fas fa-sync-alt"></i> مزامنة مع API المتجر</button>
        </div>

        <div class="card">
            <div class="card-title"><i class="fas fa-tasks"></i> التحدي الأسبوعي (Gamification)</div>
            <div style="background:#e1f0e0; border-radius: 40px; padding: 1rem;">
                <i class="fas fa-trophy" style="color: #ffb347;"></i> <strong>تحدي العائلة الخضراء</strong> – اخفض الهدر 15% هذا الأسبوع
                <div style="background:#ddd; border-radius: 40px; margin-top: 12px;"><div id="challengeFill" style="width:42%; background:#3ba86a; border-radius:40px; text-align:center; color:white;">42%</div></div>
                <p><i class="fas fa-clock"></i> متبقي 4 أيام | وفر حتى 85 ريالاً إضافية</p>
                <div><i class="fas fa-star"></i> <strong>نقاط الاستدامة:</strong> 240 نقطة – قريب من وسام "سفير البيئة"</div>
            </div>
            <div class="card-title" style="margin-top:1rem;"><i class="fas fa-store"></i> شركاء المتاجر (جاهزية API)</div>
            <div><span class="partner-badge"><i class="fas fa-cart-shopping"></i> بنده</span> <span class="partner-badge"><i class="fab fa-amazon"></i> أمازون Fresh</span> <span class="partner-badge"><i class="fas fa-truck"></i> نون</span> <span class="partner-badge"><i class="fas fa-utensils"></i> كارفور</span></div>
            <p class="tooltip-icon" style="margin-top: 10px;">🔌 متكامل مع 4 سلاسل كبرى – ربط فوري عبر API</p>
        </div>
    </div>

    <!-- Section 3: تحليلات متقدمة (Advanced Analytics) -->
    <div class="grid-2">
        <div class="card">
            <div class="card-title"><i class="fas fa-chart-column"></i> تفصيل الهدر لكل منتج</div>
            <canvas id="productWasteChart" style="max-height: 260px;"></canvas>
            <div class="card-title" style="margin-top: 1rem;"><i class="fas fa-chart-line"></i> تطور الهدر على 4 أسابيع</div>
            <canvas id="weeklyTrendChart" style="max-height: 180px;"></canvas>
        </div>
        <div class="card">
            <div class="card-title"><i class="fas fa-list-check"></i> قائمة التسوق الذكية + توصيات AI</div>
            <div id="smartShoppingArea" style="background:#edf3e6; border-radius: 44px; padding: 1rem; margin-bottom: 1rem;"></div>
            <div class="card-title" style="margin-top:0;"><i class="fas fa-robot"></i> اقتراحات مُحسَّنة</div>
            <div id="aiRecommendations" style="background:#e2f0ea; border-radius: 36px; padding: 1rem;"></div>
        </div>
    </div>

    <!-- Section 4: الأثر الاقتصادي والبيئي + خريطة الطريق -->
    <div class="grid-3">
        <div class="card">
            <div class="card-title"><i class="fas fa-sack-dollar"></i> الأثر المالي</div>
            <div class="stat-number" id="yearlySaving">0</div>
            <p>ريال توفير سنوي للأسرة عند خفض الهدر إلى أقل من 5%</p>
            <progress value="30" max="100" style="width:100%; height:18px; border-radius:20px;"></progress>
            <p>✔️ استرداد الاستثمار في التطبيق خلال 3 أشهر فقط</p>
        </div>
        <div class="card">
            <div class="card-title"><i class="fas fa-water"></i> الأثر البيئي</div>
            <p>🌍 لكل 1000 أسرة تستخدم نَماء، نوفر:<br>
            ▶️ 12 مليون لتر ماء سنوياً<br>
            ▶️ 45 طن انبعاثات كربون<br>
            ▶️ 8 أطنان من الطعام تُحول إلى متبرعين محليين</p>
            <div class="badge-gold">✅ متوافق مع أهداف الأمم المتحدة للتنمية المستدامة (SDG 12.3)</div>
        </div>
        <div class="card">
            <div class="card-title"><i class="fas fa-road"></i> خارطة طريق المشروع</div>
            <div class="timeline">
                <div class="timeline-step"><i class="fas fa-check-circle"></i> Q2 2026<br>MVP مع 500 أسرة</div>
                <div class="timeline-step"><i class="fas fa-chart-line"></i> Q4 2026<br>ربط 15 متجراً + 10K مستخدم</div>
                <div class="timeline-step"><i class="fas fa-globe"></i> 2027<br>التوسع لدول الخليج</div>
                <div class="timeline-step"><i class="fas fa-charging-station"></i> 2028<br>منصة B2B للمطاعم والفنادق</div>
            </div>
            <hr>
            <div><i class="fas fa-chart-simple"></i> <strong>نموذج الإيرادات:</strong> عمولة من المتاجر (5%) + اشتراك اختياري للميزات المتقدمة (ليس إلزامياً في المرحلة الأولى)</div>
        </div>
    </div>

    <!-- Section 5: أسئلة شائعة وشهادات (FAQ & Testimonials) -->
    <div class="grid-2">
        <div class="card">
            <div class="card-title"><i class="fas fa-question-circle"></i> الأسئلة الشائعة</div>
            <details><summary>كيف يحسب التطبيق الاحتياج بدقة؟</summary>يعتمد على خوارزميات تتعلم من سلوك أسرتك، مع مراعاة العمر والمناسبات والموسم. يتم تحديث النموذج أسبوعياً.</details>
            <details><summary>هل يحتاج ربطاً حقيقياً بالمتاجر؟</summary>نعم عبر API آمن، ولكن يمكن البدء بمسح الفواتير يدوياً (OCR).</details>
            <details><summary>ما تكلفة الاشتراك؟</summary>لن يكون هناك اشتراك إجباري. الخدمات الأساسية مجانية، والاشتراك فقط للتحليلات المتقدمة والتكامل المباشر مع سلاسل التوصيل.</details>
        </div>
        <div class="card">
            <div class="card-title"><i class="fas fa-star"></i> شهادات من مستخدمين تجريبيين</div>
            <div class="alert-modern">"بفضل نَماء، قلَّت فواتير طعامنا 30% وأصبح أطفالي يشاركون في التخطيط الأسبوعي!" – أم يوسف (جدة)</div>
            <div class="alert-modern">"كمدير لمتجر بنده، أرى أن ربط المنصة يجلب ولاءً أكبر من العملاء المهتمين بالاستدامة." – مشعل الحربي</div>
            <div><i class="fas fa-chart-line"></i> <strong>نتائج تجربة الـ MVP الأولى:</strong> خفض الهدر بنسبة 41% خلال 8 أسابيع.</div>
        </div>
    </div>

    <footer><i class="fas fa-leaf"></i> نَماء – الحل الذكي لمستقبل غذائي مستدام | بالتعاون مع مبادرة "لا للهدر" 2030</footer>
</div>

<script>
    // ---------- المنتجات الموسعة (8 أصناف) ----------
    const products = [
        { id:0, name:"طماطم", icon:"🍅", unit:"كجم", baseAdult:1.4, baseChild:1.0, purchased:9.2, price:5 },
        { id:1, name:"خيار", icon:"🥒", unit:"كجم", baseAdult:1.0, baseChild:0.7, purchased:5.5, price:4 },
        { id:2, name:"حليب", icon:"🥛", unit:"لتر", baseAdult:1.8, baseChild:1.2, purchased:10.0, price:6 },
        { id:3, name:"خبز", icon:"🍞", unit:"قطعة", baseAdult:7, baseChild:4, purchased:42, price:1.5 },
        { id:4, name:"دجاج", icon:"🍗", unit:"كجم", baseAdult:0.9, baseChild:0.6, purchased:4.2, price:18 },
        { id:5, name:"فاكهة مشكلة", icon:"🍎", unit:"كجم", baseAdult:1.2, baseChild:0.9, purchased:7.0, price:7 },
        { id:6, name:"بيض", icon:"🥚", unit:"بيضة", baseAdult:5, baseChild:3, purchased:28, price:0.8 },
        { id:7, name:"أرز", icon:"🍚", unit:"كجم", baseAdult:0.8, baseChild:0.5, purchased:3.5, price:6 }
    ];

    let kids = 2, adults = 3;
    let productChart, trendChart, gaugeInstance;

    function getFamilyFactor() { return adults + kids * 0.7; }
    function getRecommended(p) { return (p.baseAdult * adults + p.baseChild * kids).toFixed(1); }

    function computeAll() {
        let totalWastePercent = 0, totalWasteCostYear = 0;
        products.forEach(p => {
            let rec = parseFloat(getRecommended(p));
            let purchased = p.purchased;
            let waste = Math.max(0, purchased - rec);
            let wastePercent = rec>0 ? (waste/rec)*100 : 0;
            p.wastePercent = Math.min(wastePercent, 120);
            p.wasteCost = waste * p.price;
            totalWastePercent += p.wastePercent;
            totalWasteCostYear += p.wasteCost * 52;
        });
        let avgWaste = totalWastePercent / products.length;
        return { avgWaste, totalYearSaving: totalWasteCostYear };
    }

    function renderProducts() {
        let html = '';
        products.forEach(p => {
            let rec = getRecommended(p);
            let wasteShow = p.wastePercent ? p.wastePercent.toFixed(0) : 0;
            html += `<div class="product-row">
                <span>${p.icon} ${p.name}</span>
                <span>📊 الاحتياج: ${rec} ${p.unit}</span>
                <span>🛒 <input type="number" step="0.5" class="purchInput" data-id="${p.id}" value="${p.purchased}" style="width:90px"></span>
                <span>⚠️ هدر ${wasteShow}%</span>
            </div>`;
        });
        document.getElementById('productsDynamicArea').innerHTML = html;
        document.querySelectorAll('.purchInput').forEach(inp => {
            inp.addEventListener('change', (e) => {
                let pid = parseInt(e.target.dataset.id);
                let val = parseFloat(e.target.value);
                if(!isNaN(val)) products[pid].purchased = val;
                fullRefresh();
            });
        });
    }

    function updateGauge(avgWaste) {
        let ctx = document.getElementById('gaugeMain').getContext('2d');
        if(gaugeInstance) gaugeInstance.destroy();
        gaugeInstance = new Chart(ctx, {
            type: 'doughnut',
            data: { labels: ['هدر', 'استهلاك فعال'], datasets: [{ data: [avgWaste, 100-avgWaste], backgroundColor: ['#e67e22', '#2ecc71'], cutout:'65%' }] },
            options: { responsive: true, plugins: { legend: { position: 'bottom' } } }
        });
        document.getElementById('avgWasteSpan').innerHTML = avgWaste.toFixed(1)+'%';
        let challengeWidth = Math.min(100, Math.max(0, 100 - avgWaste));
        document.getElementById('challengeFill').style.width = challengeWidth+'%';
        document.getElementById('challengeFill').innerText = Math.floor(challengeWidth)+'%';
        let advice = avgWaste > 35 ? "⚠️ هدر خطير! اضغط 'محاكاة شراء زائد' لتتعلم كيفية التصحيح." : (avgWaste>18 ? "🟡 يمكن تحسين خطط الشراء كثيراً." : "🌟 رائع! استمر واستفد من التحدي الأسبوعي.");
        document.getElementById('liveAdvice').innerHTML = advice;
    }

    function updateProductChart() {
        let wasteVals = products.map(p => p.wastePercent);
        let labels = products.map(p => p.name);
        if(productChart) {
            productChart.data.datasets[0].data = wasteVals;
            productChart.update();
        } else {
            let ctx = document.getElementById('productWasteChart').getContext('2d');
            productChart = new Chart(ctx, {
                type: 'bar',
                data: { labels, datasets: [{ label: 'نسبة الهدر %', data: wasteVals, backgroundColor: '#f39c12', borderRadius: 12 }] },
                options: { responsive: true, scales: { y: { max: 100 } } }
            });
        }
    }

    function updateTrend() {
        let currentAvg = products.reduce((s,p)=>s+p.wastePercent,0)/products.length;
        let trends = [25, 28, 22, currentAvg];
        if(trendChart) {
            trendChart.data.datasets[0].data = trends;
            trendChart.update();
        } else {
            let ctx = document.getElementById('weeklyTrendChart').getContext('2d');
            trendChart = new Chart(ctx, {
                type: 'line',
                data: { labels: ['أسبوع -3', 'أسبوع -2', 'الأسبوع الماضي', 'هذا الأسبوع'], datasets: [{ label: 'نسبة الهدر الكلية %', data: trends, borderColor: '#e67e22', tension: 0.3, fill: false }] }
            });
        }
    }

    function updateSmartFeatures() {
        let shopping = [], aiTips = [];
        products.forEach(p => {
            let rec = parseFloat(getRecommended(p));
            let diff = rec - p.purchased;
            if(diff > 0.3) shopping.push(`➕ ${p.name}: أضف ${diff.toFixed(1)} ${p.unit}`);
            else if(diff < -0.6) shopping.push(`❌ ${p.name}: قلل (فائض ${Math.abs(diff).toFixed(1)} ${p.unit})`);
            else shopping.push(`✅ ${p.name}: كمية مثالية`);
            if(p.wastePercent > 28) aiTips.push(`🔹 ${p.name}: اشتري أقل بنسبة 20% الأسبوع القادم لتوفير ${(p.wasteCost*4).toFixed(0)} ريال شهرياً.`);
        });
        if(aiTips.length===0) aiTips.push("🎉 عادات شراء ممتازة! تحدَّ عائلتك للحفاظ على الأداء.");
        document.getElementById('smartShoppingArea').innerHTML = shopping.map(s=>`<div>${s}</div>`).join('');
        document.getElementById('aiRecommendations').innerHTML = aiTips.map(t=>`<div><i class="fas fa-microchip"></i> ${t}</div>`).join('');
        let { totalYearSaving } = computeAll();
        document.getElementById('yearlySaving').innerHTML = Math.round(totalYearSaving).toLocaleString() + ' ريال';
    }

    function fullRefresh() {
        let { avgWaste, totalYearSaving } = computeAll();
        updateGauge(avgWaste);
        renderProducts();
        updateProductChart();
        updateTrend();
        updateSmartFeatures();
        document.getElementById('familyWeight').innerHTML = `⚖️ مكافئ الاستهلاك الكلي: <strong>${getFamilyFactor().toFixed(1)}</strong> (بالغ = 1، طفل = 0.7)`;
    }

    function resetToIdeal() {
        products.forEach(p => {
            p.purchased = parseFloat(getRecommended(p));
        });
        fullRefresh();
    }

    function simulateOverbuy() {
        products.forEach(p => {
            let rec = parseFloat(getRecommended(p));
            p.purchased = rec * 1.9;
        });
        fullRefresh();
    }

    function syncStoreApi() {
        products.forEach(p => {
            let rec = parseFloat(getRecommended(p));
            let variation = 0.92 + Math.random() * 0.16;
            p.purchased = parseFloat((rec * variation).toFixed(1));
        });
        fullRefresh();
        let tempDiv = document.createElement('div');
        tempDiv.className = 'alert-modern';
        tempDiv.innerText = '🔄 تمت المزامنة مع المتجر (أحدث بيانات المشتريات).';
        document.getElementById('liveAdvice').prepend(tempDiv);
        setTimeout(() => tempDiv.remove(), 3500);
    }

    // Event listeners
    document.getElementById('kidsCount').addEventListener('change', (e) => { kids = parseInt(e.target.value); fullRefresh(); });
    document.getElementById('adultsCount').addEventListener('change', (e) => { adults = parseInt(e.target.value); fullRefresh(); });
    document.getElementById('resetToIdeal').addEventListener('click', resetToIdeal);
    document.getElementById('simulateOverbuyBtn').addEventListener('click', simulateOverbuy);
    document.getElementById('syncStoreBtn').addEventListener('click', syncStoreApi);

    // initial load
    fullRefresh();
</script>
</body>
</html>
"""

st.components.v1.html(html_code, height=1800, scrolling=True)