"""
生成中文电商评论数据集

数据表：
  1. products  — 商品信息（电子产品类）
  2. users     — 用户信息
  3. reviews   — 中文评论（含评分、评论文本、点赞数等）
"""
import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

script_dir = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(script_dir, 'data')

N_USERS = 1000
N_REVIEWS = 3500
DATE_START = datetime(2024, 6, 1)
DATE_END = datetime(2026, 6, 1)

# ==================== 商品表 ====================
products = [
    # 手机
    {'product_id': 'P001', 'product_name': '华为 Mate 60 Pro', 'category': '智能手机', 'brand': '华为', 'price': 6999},
    {'product_id': 'P002', 'product_name': 'iPhone 15 Pro Max', 'category': '智能手机', 'brand': '苹果', 'price': 9999},
    {'product_id': 'P003', 'product_name': '小米14 Ultra', 'category': '智能手机', 'brand': '小米', 'price': 5999},
    {'product_id': 'P004', 'product_name': 'OPPO Find X7', 'category': '智能手机', 'brand': 'OPPO', 'price': 4599},
    {'product_id': 'P005', 'product_name': 'vivo X100 Pro', 'category': '智能手机', 'brand': 'vivo', 'price': 4999},
    # 耳机
    {'product_id': 'P006', 'product_name': 'AirPods Pro 2', 'category': '蓝牙耳机', 'brand': '苹果', 'price': 1899},
    {'product_id': 'P007', 'product_name': '华为 FreeBuds Pro 3', 'category': '蓝牙耳机', 'brand': '华为', 'price': 1499},
    {'product_id': 'P008', 'product_name': '小米 Buds 4 Pro', 'category': '蓝牙耳机', 'brand': '小米', 'price': 999},
    {'product_id': 'P009', 'product_name': '索尼 WH-1000XM5', 'category': '头戴耳机', 'brand': '索尼', 'price': 2499},
    {'product_id': 'P010', 'product_name': '漫步者 NeoBuds Pro 2', 'category': '蓝牙耳机', 'brand': '漫步者', 'price': 699},
    # 充电宝
    {'product_id': 'P011', 'product_name': '小米充电宝 20000mAh', 'category': '充电宝', 'brand': '小米', 'price': 149},
    {'product_id': 'P012', 'product_name': '罗马仕 30000mAh 快充', 'category': '充电宝', 'brand': '罗马仕', 'price': 199},
    {'product_id': 'P013', 'product_name': 'Anker 磁吸无线充电宝', 'category': '充电宝', 'brand': '安克', 'price': 299},
    # 智能手表
    {'product_id': 'P014', 'product_name': 'Apple Watch Ultra 2', 'category': '智能手表', 'brand': '苹果', 'price': 6499},
    {'product_id': 'P015', 'product_name': '华为 Watch GT 4', 'category': '智能手表', 'brand': '华为', 'price': 2488},
    {'product_id': 'P016', 'product_name': '小米手表 S3', 'category': '智能手表', 'brand': '小米', 'price': 799},
    # 平板
    {'product_id': 'P017', 'product_name': 'iPad Pro M4', 'category': '平板电脑', 'brand': '苹果', 'price': 8999},
    {'product_id': 'P018', 'product_name': '华为 MatePad Pro 13.2', 'category': '平板电脑', 'brand': '华为', 'price': 5699},
    {'product_id': 'P019', 'product_name': '小米平板 6S Pro', 'category': '平板电脑', 'brand': '小米', 'price': 3299},
    # 键盘鼠标
    {'product_id': 'P020', 'product_name': '罗技 MX Master 3S', 'category': '鼠标', 'brand': '罗技', 'price': 699},
    {'product_id': 'P021', 'product_name': '机械师 K500 机械键盘', 'category': '键盘', 'brand': '机械师', 'price': 299},
    {'product_id': 'P022', 'product_name': '京东京造 K8 蓝牙键盘', 'category': '键盘', 'brand': '京东京造', 'price': 459},
    # 音箱
    {'product_id': 'P023', 'product_name': '哈曼卡顿 Aura Studio 4', 'category': '蓝牙音箱', 'brand': '哈曼卡顿', 'price': 2699},
    {'product_id': 'P024', 'product_name': 'JBL Flip 6', 'category': '蓝牙音箱', 'brand': 'JBL', 'price': 899},
    {'product_id': 'P025', 'product_name': '小爱音箱 Pro', 'category': '智能音箱', 'brand': '小米', 'price': 299},
]

df_products = pd.DataFrame(products)
df_products.to_csv(os.path.join(data_dir, 'products.csv'), index=False, encoding='utf-8-sig')
print(f'[products] {len(df_products)} rows')

# ==================== 用户表 ====================
platforms = ['淘宝', '京东', '拼多多', '抖音电商']
user_levels = ['普通用户', 'Plus会员', '钻石会员', '金牌会员']
user_level_weights = [0.5, 0.25, 0.15, 0.1]

users = []
for i in range(N_USERS):
    platform = random.choice(platforms)
    reg_days = random.randint(30, 1500)
    reg_date = DATE_END - timedelta(days=reg_days)
    level = random.choices(user_levels, weights=user_level_weights)[0]
    users.append({
        'user_id': f'U{i+1:05d}',
        'username': f'用户_{random.choice(["小明","小红","大白","老王","小李","小张","静静","大壮","慢慢","跳跳","可乐","奶茶","雪花","阳光","微风","星辰"])}{random.randint(10,999)}',
        'platform': platform,
        'user_level': level,
        'registration_date': reg_date.strftime('%Y-%m-%d'),
    })

df_users = pd.DataFrame(users)
df_users.to_csv(os.path.join(data_dir, 'users.csv'), index=False, encoding='utf-8-sig')
print(f'[users] {len(df_users)} rows')

# ==================== 评论模板库 ====================

# ---- 好评模板 ----
positive_templates = [
    "{product}到手了，{quality_desc}，{feature_desc}，非常满意！",
    "第二次购买了，{quality_desc}，{feature_desc}，{price_desc}。",
    "物流很快，包装完好。{product}{quality_desc}，{feature_desc}，推荐购买！",
    "{quality_desc}！{feature_desc}，{price_desc}。五星好评！",
    "用了一周来评价，{quality_desc}，{feature_desc}，{use_exp}。",
    "对比了好几家才选的这个{product}，没让我失望，{quality_desc}。",
    "颜值很高，{quality_desc}，{feature_desc}，朋友看到也想买。",
    "购买{product}的时候还有点犹豫，收到后{quality_desc}，{price_desc}。",
    "很好用！{feature_desc}，{quality_desc}。{service}也很到位。",
    "没想到这个价格能买到这么好的{product}，{quality_desc}，{feature_desc}。",
    "{feature_desc}，{quality_desc}，给家里人买的，都很喜欢。",
    "已经推荐给同事了，{quality_desc}，{feature_desc}，{price_desc}。",
    "这个{product}真的绝了，{quality_desc}，{feature_desc}，值得入手！",
    "从下单到收货才两天，{quality_desc}，{feature_desc}，满意！",
    "做工精细，{quality_desc}，{feature_desc}，{use_exp}，强烈推荐。",
]

positive_quality = [
    "做工非常精致", "手感特别好", "质感没得说", "做工很扎实",
    "细节处理得很好", "质量杠杠的", "跟描述完全一致",
    "用料很足", "品控做得不错", "质量超出预期",
]

positive_feature = [
    "功能很全面", "性能提升明显", "用起来很流畅",
    "续航真的强", "音质太棒了", "拍照效果绝了",
    "屏幕显示效果很好", "反应速度很快", "操作很顺手",
    "连接很稳定", "戴起来很舒服", "降噪效果惊艳",
    "充电特别快", "界面很简洁好用", "兼容性很好",
]

positive_price = [
    "性价比超高", "这个价位无敌了", "很划算",
    "物超所值", "比实体店便宜多了", "这价格真香",
]

positive_use_exp = [
    "日常使用完全够用", "办公效率提升了不少", "打游戏体验很好",
    "跑步戴着很稳", "出差带着很方便", "学习做笔记特别好用",
]

positive_service = [
    "客服态度", "售后服务", "售后客服",
]

negative_templates = [
    "用了不到{time_desc}就出问题了，{problem_desc}，很失望。",
    "{product}收到后{quality_bad_desc}，{problem_desc}，不推荐。",
    "物流太慢了，{delivery_desc}。而且{problem_desc}。",
    "{problem_desc}，找客服{support_bad_desc}，体验很差。",
    "买之前看评价还不错，结果{quality_bad_desc}，{problem_desc}。",
    "{quality_bad_desc}，{problem_desc}，{price_bad_desc}。",
    "第一次差评给这个{product}，{problem_desc}，{quality_bad_desc}。",
    "包装就一个塑料袋，收到都{damage_desc}。{problem_desc}，太糟心了。",
    "{problem_desc}。{support_bad_desc}，这种售后谁敢买？",
    "用了一个月不到，{problem_desc}，{quality_bad_desc}。差评！",
]

negative_time = ["一周", "三天", "半个月", "一个月", "两个月", "几个小时"]

negative_quality = [
    "做工很粗糙", "质感很差", "塑料感很强", "有异味",
    "缝隙很大", "按键松动", "跟图片完全不一样", "做工明显有瑕疵",
    "材质很廉价", "有明显的划痕", "和描述严重不符",
]

negative_problems = {
    "智能手机": [
        "屏幕有坏点", "信号很差", "发热严重", "续航完全不行",
        "摄像头进灰了", "系统经常卡顿", "指纹识别不灵敏", "WiFi频繁断连",
    ],
    "蓝牙耳机": [
        "左耳没有声音", "连接经常断开", "续航达不到宣传的一半",
        "降噪效果几乎为零", "戴久了耳朵疼", "有电流声",
    ],
    "头戴耳机": [
        "夹头很不舒服", "皮套用了几天就开裂了", "蓝牙连接不稳定",
        "声音延迟很明显", "降噪没什么效果",
    ],
    "充电宝": [
        "充两次就没电了", "快充根本不支持", "发热烫手",
        "充电速度特别慢", "接口松动接触不良", "指示灯不准",
    ],
    "智能手表": [
        "心率监测不准", "GPS定位偏差很大", "续航只有一天",
        "APP同步经常失败", "抬腕亮屏不灵敏",
    ],
    "平板电脑": [
        "屏幕有漏光", "手写笔延迟明显", "续航不如宣传",
        "有应用闪退现象", "外放声音有杂音",
    ],
    "鼠标": [
        "滚轮有异响", "蓝牙连接断断续续", "双击问题",
        "手感不好握着累",
    ],
    "键盘": [
        "有几个键手感不对", "灯光效果不稳定", "蓝牙延迟大",
        "按键有弹簧音",
    ],
    "蓝牙音箱": [
        "低音几乎没有", "最大音量破音", "防水不达标",
        "续航严重缩水",
    ],
    "智能音箱": [
        "语音识别率很低", "经常自己唤醒", "支持的智能家居太少",
        "反应特别慢",
    ],
}

negative_delivery = [
    "等了十天才到", "包装盒都压扁了", "快递暴力运输导致盒子破损",
    "发货拖了五天", "催了好几次才发货",
]

negative_support = [
    "半天不回复", "一直踢皮球", "推卸责任",
    "态度很差", "说好的退换货不兑现", "让我自己联系厂家",
]

negative_price = [
    "完全不值这个价", "性价比太低了", "买完就降价了不给保价",
    "同价位其他品牌好太多",
]

negative_damage = [
    "外壳磕了个坑", "屏幕有条划痕", "边角有磨损",
    "包装严重变形", "像是别人退过的",
]

neutral_templates = [
    "还行吧，{neutral_desc}，{neutral_but}。",
    "一般般，{neutral_desc}。{neutral_but}，给个中评。",
    "不算好也不算差，{neutral_desc}，{neutral_but}。",
    "凑合用吧，{neutral_desc}，{neutral_but}，不如预期。",
    "普普通通，{neutral_desc}，{neutral_but}。",
]

neutral_desc = [
    "功能基本满足需求", "价格中规中矩", "外观还算可以",
    "质量过得去", "该有的功能都有",
]

neutral_but = [
    "但也没有特别惊喜", "但是没有想象中好", "不过确实有些细节做得不够",
    "但对比同价位产品优势不大", "但一些小毛病让我有点介意",
    "包装比较简单", "物流配送一般",
]

# ==================== 生成评论 ====================

def generate_review(product, rating):
    """生成一条中文评论"""
    pname = product['product_name']
    cat = product['category']
    price = product['price']

    if rating >= 4:
        # 好评
        template = random.choice(positive_templates)
        quality = random.choice(positive_quality)
        feature = random.choice(positive_feature)
        price_desc = random.choice(positive_price) if random.random() < 0.4 else ""
        use_exp = random.choice(positive_use_exp) if random.random() < 0.5 else ""
        service = random.choice(positive_service) + ("很好" if random.random() < 0.5 else "也不错")

        # 特殊好评：简短版
        short_reviews = [
            f"好评！{pname}真心不错，推荐购买。",
            f"质量很好，物流快，{pname}值得买！",
            f"很不错，已经是回头客了。",
            f"{pname}太香了，强烈推荐！",
            f"一直在用这个品牌，质量一如既往的好。",
            f"用着很舒服，没有失望，好评！",
            f"好！很好！非常好！重要的事说三遍。",
            f"价格合适，品质到位，没什么可挑剔的。",
        ]

        if random.random() < 0.15:
            return random.choice(short_reviews)

        review_text = template.format(
            product=pname,
            quality_desc=quality,
            feature_desc=feature,
            price_desc=price_desc,
            use_exp=use_exp,
            service=service,
        )
        return review_text

    elif rating <= 2:
        # 差评
        template = random.choice(negative_templates)
        time_desc = random.choice(negative_time)
        quality_bad = random.choice(negative_quality)
        problems = negative_problems.get(cat, negative_problems['蓝牙耳机'])
        problem = random.choice(problems)
        delivery = random.choice(negative_delivery)
        support_bad = random.choice(negative_support)
        price_bad = random.choice(negative_price)
        damage = random.choice(negative_damage)

        # 短差评
        short_bad = [
            f"太差了，{problem}，不推荐！",
            f"垃圾，{quality_bad}，建议大家别买。",
            f"收到就后悔了，{problem}。",
            f"差评！{problem}，客服还不处理。",
            f"完全不行，{quality_bad}，不值这个价钱。",
        ]
        if random.random() < 0.1:
            return random.choice(short_bad)

        review_text = template.format(
            product=pname,
            time_desc=time_desc,
            problem_desc=problem,
            quality_bad_desc=quality_bad,
            delivery_desc=delivery,
            support_bad_desc=support_bad,
            price_bad_desc=price_bad,
            damage_desc=damage,
        )
        return review_text

    else:
        # 中评 (rating = 3)
        template = random.choice(neutral_templates)
        nd = random.choice(neutral_desc)
        nb = random.choice(neutral_but)
        return template.format(neutral_desc=nd, neutral_but=nb)


# ==================== 生成全部评论 ====================
reviews = []
review_id = 1

# 评分分布：模拟真实电商（好评偏多）
rating_weights = [0.05, 0.08, 0.17, 0.30, 0.40]  # 1星~5星

# 确保每个商品都有一定的评论量
for product in products:
    n_reviews_product = random.randint(80, 250)
    for _ in range(n_reviews_product):
        rating = random.choices([1, 2, 3, 4, 5], weights=rating_weights)[0]

        # 评论日期（最近两年内，越近越多）
        days_back = int(np.random.exponential(200))
        days_back = min(days_back, 730)
        review_date = DATE_END - timedelta(days=days_back)

        # 用户
        user = df_users.sample(1).iloc[0]

        # 生成评论文本
        review_text = generate_review(product, rating)

        # 点赞数（好评通常更多赞）
        base_likes = {1: 0, 2: 1, 3: 3, 4: 8, 5: 15}[rating]
        likes = max(0, int(np.random.poisson(base_likes)))

        # 是否有追评
        has_followup = random.random() < 0.08

        reviews.append({
            'review_id': f'R{review_id:05d}',
            'product_id': product['product_id'],
            'user_id': user['user_id'],
            'rating': rating,
            'review_text': review_text,
            'review_date': review_date.strftime('%Y-%m-%d'),
            'likes': likes,
            'platform': user['platform'],
            'has_followup': has_followup,
        })
        review_id += 1

# 截取到目标数量附近
df_reviews = pd.DataFrame(reviews)
if len(df_reviews) > N_REVIEWS:
    df_reviews = df_reviews.sample(N_REVIEWS, random_state=42)

df_reviews = df_reviews.sort_values('review_date').reset_index(drop=True)
df_reviews['review_id'] = [f'R{i+1:05d}' for i in range(len(df_reviews))]

# 加一些追评文本
followup_templates = [
    "追评：用了一段时间了，确实不错，之前的担心多余了。",
    "追评：卖家联系解决了问题，态度很好，改好评了。",
    "追评：用了两个月就坏了，质量真的不行。",
    "追评：之前说的毛病确实存在，现在更严重了。",
    "追评：售后给换了个新的，目前用得还行。",
]

for idx in df_reviews[df_reviews['has_followup']].index[:50]:
    df_reviews.at[idx, 'review_text'] += ' || ' + random.choice(followup_templates)

df_reviews.to_csv(os.path.join(data_dir, 'reviews.csv'), index=False, encoding='utf-8-sig')
print(f'[reviews] {len(df_reviews)} rows')

# ==================== 数据概览 ====================
print('\n' + '=' * 50)
print('数据集概览')
print('=' * 50)
print(f'商品数: {len(df_products)}')
print(f'用户数: {len(df_users)}')
print(f'评论数: {len(df_reviews)}')
print(f'\n评分分布:')
for r in [5,4,3,2,1]:
    cnt = (df_reviews['rating'] == r).sum()
    pct = cnt / len(df_reviews) * 100
    bar = '█' * int(pct / 2)
    print(f'  {r}星: {cnt:5d} ({pct:5.1f}%) {bar}')
print(f'\n平均评分: {df_reviews["rating"].mean():.2f}')
print(f'总点赞数: {df_reviews["likes"].sum():,}')
print(f'日期范围: {df_reviews["review_date"].min()} ~ {df_reviews["review_date"].max()}')
print(f'追评占比: {df_reviews["has_followup"].mean()*100:.1f}%')

# 打印几条示例评论
print('\n示例评论:')
for _, r in df_reviews.sample(5).iterrows():
    print(f'  [{r["rating"]}星] {r["review_text"][:80]}...')
