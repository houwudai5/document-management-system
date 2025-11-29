// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 功能卡片悬停效果
    const cards = document.querySelectorAll('.feature-card');
    
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
    
    // CTA按钮点击效果
    const ctaButtons = document.querySelectorAll('.cta-button');
    
    ctaButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            // 添加点击波纹效果
            const ripple = document.createElement('span');
            ripple.classList.add('ripple');
            this.appendChild(ripple);
            
            // 移除波纹效果
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
    
    // 平滑滚动效果
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // 页面滚动时的头部效果
    window.addEventListener('scroll', function() {
        const header = document.querySelector('header');
        if (window.scrollY > 50) {
            header.style.opacity = '0.9';
        } else {
            header.style.opacity = '1';
        }
    });
});

// 显示系统信息
function showSystemInfo() {
    const info = {
        name: "智能文件资源管理系统",
        version: "1.0.0",
        description: "基于AI技术的智能文件分类、管理和同步解决方案"
    };
    
    alert(`系统名称: ${info.name}\n版本: ${info.version}\n描述: ${info.description}`);
}

// 模拟文件上传功能
function simulateFileUpload() {
    const fileName = prompt("请输入要上传的文件名:");
    if (fileName) {
        // 模拟上传过程
        const progressBar = document.createElement('div');
        progressBar.innerHTML = `
            <div style="position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); 
                        background: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 20px rgba(0,0,0,0.3); z-index: 1000;">
                <h3>正在上传文件: ${fileName}</h3>
                <div style="width: 300px; height: 20px; background: #f0f0f0; border-radius: 10px; overflow: hidden; margin: 10px 0;">
                    <div id="progress-bar" style="width: 0%; height: 100%; background: linear-gradient(90deg, #667eea, #764ba2); 
                          border-radius: 10px; transition: width 0.3s ease;"></div>
                </div>
                <div id="progress-text">0%</div>
            </div>
        `;
        document.body.appendChild(progressBar);
        
        // 模拟进度条动画
        let progress = 0;
        const interval = setInterval(() => {
            progress += Math.random() * 10;
            if (progress >= 100) {
                progress = 100;
                clearInterval(interval);
                setTimeout(() => {
                    progressBar.remove();
                    alert(`文件 "${fileName}" 上传成功！`);
                }, 500);
            }
            document.getElementById('progress-bar').style.width = progress + '%';
            document.getElementById('progress-text').textContent = Math.round(progress) + '%';
        }, 200);
    }
}

// 初始化页面
function initPage() {
    // 添加页面加载动画
    const container = document.querySelector('.container');
    container.style.opacity = '0';
    container.style.transform = 'translateY(20px)';
    
    setTimeout(() => {
        container.style.transition = 'all 0.6s ease';
        container.style.opacity = '1';
        container.style.transform = 'translateY(0)';
    }, 100);
    
    // 添加欢迎消息
    console.log('%c欢迎使用智能文件资源管理系统!', 'color: #667eea; font-size: 16px; font-weight: bold;');
    console.log('%c系统已准备就绪，随时为您服务。', 'color: #764ba2; font-size: 14px;');
}

// 页面加载完成后初始化
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initPage);
} else {
    initPage();
}

// 添加全局错误处理
window.addEventListener('error', function(e) {
    console.error('页面发生错误:', e.error);
});

// 添加未处理的Promise拒绝处理
window.addEventListener('unhandledrejection', function(e) {
    console.error('未处理的Promise拒绝:', e.reason);
});
