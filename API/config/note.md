## 📌 总结方法（用自己的话）

你应该能说出一句话：

> “`st.set_page_config` 就是用来设置 Streamlit 页面外观的，比如标题、图标、布局、侧边栏和菜单。”
> 

---

## 🚦 学习重点（必学 vs 可跳过）

- **必学：**
    - `page_title` → 网页标签上的名字
    - `page_icon` → 网页的小图标（favicon）
    - `layout` → 页面布局（居中 / 宽屏）
    - `initial_sidebar_state` → 侧边栏默认状态
    - `menu_items` → 顶部菜单配置
- **可跳过：**
    - 多次调用的继承逻辑（初学时只用一次就够）
    - Material Icons 的黑白限制（先不用管）

---

## ⚠️ 容易误解的点

1. **`None` 并不是“空字符串”**，而是 Python 的特殊值，意思是“不设置”。
2. **多次调用会覆盖之前的设置**，不是“叠加”，而是“后面指定的参数替换前面的”。
3. **`menu_items` 是字典**，里面的键必须是固定的几个（`Get Help`、`Report a Bug`、`About`），不是随便写。

---

## 🧩 代码逐字拆解

示例代码：

```python
import streamlit as st

st.set_page_config(
    page_title="Ex-stream-ly Cool App",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)
```

逐字解释：

- `import` → 导入模块的关键字
- `streamlit` → 库的名字
- `as st` → 给库起个短名字，后面用 `st` 代替
- `st.set_page_config(` → 调用函数，设置页面配置

参数逐个：

- `page_title="Ex-stream-ly Cool App"`
    - `page_title` → 浏览器标签上的文字
    - `"Ex-stream-ly Cool App"` → 你自己写的名字
- `page_icon="🧊"`
    - `page_icon` → 标签上的小图标
    - `"🧊"` → 一个 emoji
- `layout="wide"`
    - `layout` → 页面布局
    - `"wide"` → 宽屏模式
- `initial_sidebar_state="expanded"`
    - `initial_sidebar_state` → 侧边栏状态
    - `"expanded"` → 默认展开
- `menu_items={...}`
    - `{}` → 字典（键值对集合）
    - `'Get Help': 'https://...'` → 点击菜单跳转到帮助网址
    - `'Report a bug': 'https://...'` → 点击菜单跳转到 bug 报告网址
    - `'About': "# This is a header..."` → 弹窗里显示 Markdown 文本
- `)` → 函数结束

---

## 🛠️ 你应该在代码框里做什么

1. **复制示例代码**到你的 `app.py` 文件。
2. **运行 `streamlit run app.py`**，看看页面效果。
3. **尝试修改参数**，比如换标题、换 emoji、改布局。

---

## 🔄 你可以尝试的修改

- 把 `page_title` 改成 `"我的第一个 MVP"`
- 把 `page_icon` 改成 `"🚀"`
- 把 `layout` 改成 `"centered"` 看区别
- 把 `initial_sidebar_state` 改成 `"collapsed"`
- 在 `menu_items` 里加一个 `mailto:xxx@example.com`

---

## ✅ 验证自己理解的方法

1. **运行后检查浏览器标签** → 标题和图标是否变了？
2. **切换布局** → 页面宽度是否变化？
3. **侧边栏状态** → 是否默认展开或收起？
4. **菜单点击** → 是否跳转到你设置的网址？
5. **About 弹窗** → 是否显示你写的 Markdown？

---

---

## 🎯 3–5 条可操作的验证标准

- 我能修改标题和图标，并在浏览器里看到变化。
- 我能切换布局，页面宽度跟着变。
- 我能控制侧边栏默认展开或收起。
- 我能点击菜单，跳转到我设置的链接。
- 我能在 About 弹窗里显示自定义文字。

---

---

## 🔍 为什么页面是空白的

- `st.set_page_config` **只负责页面外观**（标题、图标、布局、菜单），它本身不会渲染任何内容。
- 如果你只写了 `st.set_page_config(...)`，页面就会是空白的，因为没有任何组件（比如文字、图表）被绘制出来。

👉 所以你需要至少加一行，比如：

```python
st.write("Hello, Streamlit!")
```

这样页面才会显示内容。

---

## 🧩 为什么改参数没变化

1. **`layout="centered"` vs `"wide"`**
    - 如果页面里没有元素（比如表格、图表），你看不出区别。
    - 要验证，可以加一个宽表格：
    
    然后切换 `layout`，你就能看到表格在居中 vs 宽屏的不同效果。
        
        ```python
        import pandas as pd
        st.dataframe(pd.DataFrame({"A": range(100)}))
        ```
        
2. **`initial_sidebar_state="collapsed"`**
    - 侧边栏必须有内容才能看到效果。
    - 加一行：
    
    再运行，你就能看到侧边栏默认是收起还是展开。
        
        ```python
        st.sidebar.write("这里是侧边栏")
        ```
        
3. **`menu_items`**
    - 只有在页面右上角的菜单里才会显示。
    - 你加的 `mailto:xxx@example.com` 是可以的，但要点开右上角的“⋮”菜单才能看到。
    - 如果你没点开菜单，就会觉得“没变化”。

---

## ✅ 验证标准（针对你的情况）

1. 页面里至少有一个 `st.write` 或 `st.dataframe`，否则永远是空白。
2. 切换 `layout` 时，表格宽度是否跟着变化。
3. 侧边栏里有内容，才能验证 `collapsed` 和 `expanded`。
4. 点击右上角菜单，才能看到 `menu_items` 的变化。
5. 修改参数后，必须重新运行 `streamlit run app.py`，否则不会刷新。

---

## 🎯 建议的练习步骤

1. 在 `set_page_config` 后面加：
    
    ```python
    st.write("我的第一个 MVP 页面")
    st.sidebar.write("侧边栏内容")
    ```
    
2. 再加一个大表格，切换 `layout` 看区别。
3. 点开右上角菜单，确认 `menu_items` 的变化。

