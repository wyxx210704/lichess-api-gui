<h1>lichess-api</h1>
<a href="https://wyxx210704.github.io/lichess-api-gui/" target="_blank">点这里查看完整文档</a>

<h2>项目介绍</h2>
<ul>
    <li>本项目为wyxx210704原创项目，继承此项目请遵循MIT协议</li>
    <li>主要功能：为lichess api添加一个图形界面，方便控制</li>
</ul>
<a href="https://github.com/wyxx210704/lichess-api-gui" target="_blank">跳转到原项目</a>

<h2>运行程序</h2>
<h3>python要求</h3>
<ul>
    <li>
        必须有这几个库
        <br>
        <ul>
            <li>PyQt6</li>
            <li>python-chess</li>
            <li>berserk</li>
            <li>pyqt6-webengine</li>
        </ul>
    </li>
    <li>请不要有<b>simplejson库</b>，就是因为运行的时候就会起冲突</li>
    <li>你可以先运行首页的<code>check.py</code>去检查运行环境</li>
    <li>满足以上要求即可运行</li>
</ul>

<h3>运行方式</h3>
<p>
    main.py从主程序运行<br>
    start_play_chess.py直接从下棋页面运行
</p>

<h3>运行结果</h3>
<p>
    在运行过程中，每一个向API发送请求的操作都要等待两三秒，这两三秒内，<b>请不要动窗口</b>，不然就会搞未响应<br>
    <br>
    首先会弹出一个登录窗口，然后按 步鄹进行登录<br>
    登录成功时会自动跳转到主窗口，登录失败就会放出报错的原因并且不会跳转，保留在这个对话框<br>
</p>