# 车载互动圣诞树 Skill

让 Codex 等支持 SKILL.md 的 AI 助手制作粒子圣诞树网站：摄像头手势、双手烟花、车机触屏替代、离线打包及免费托管准备。

这是可复用的制作流程与辅助脚本，不是已上线的网站，也不是包含第三方圣诞树代码的成品模板。

## 安装

将仓库中的 `skills/car-christmas-tree` 文件夹放入你的 AI 工具技能目录。Codex 通常使用 `~/.codex/skills/car-christmas-tree`。

也可以把本仓库地址交给 Codex，说：

> 安装这个仓库里的 skills/car-christmas-tree 技能。

## 使用

> 使用 $car-christmas-tree，制作一个银蓝粒子圣诞树网页，祝福语“圣诞快乐”，To 可填写。双手张开保持0.7秒放烟花。支持车机触屏和电脑摄像头，打包离线版，先不要公开发布。

> 使用 $car-christmas-tree，检查现有圣诞树在蔚来车机无法启动摄像头的问题，保留触屏烟花，不修改车辆系统。

> 使用 $car-christmas-tree，把已确认授权的网站整理成免费HTTPS托管包，模型本地化，报告真实测试状态。

## 包含内容

- `SKILL.md`：AI 的执行入口。
- `references/`：手势状态机、离线部署、验收及可选双屏联动。
- `scripts/package_site.py`：检查常见静态引用、排除危险文件并压缩网站。
- `scripts/serve.py`：Python 3.9+ 本机静态服务，按需开启局域网访问。
- `assets/site-config.example.json`：供生成网站时参考的配置示例。

脚本只依赖 Python 标准库：

```bash
python3 skills/car-christmas-tree/scripts/serve.py /path/to/site
python3 skills/car-christmas-tree/scripts/package_site.py /path/to/site --out /path/to/site.zip
```

打包检查不能证明动态资源完整、离线识别可用或许可完备。摄像头仍需HTTPS/localhost及设备授权；支持车机浏览器不等于支持车内摄像头。

## 权利与隐私

本仓库原创技能指令与辅助脚本使用 MIT 许可。第三方网站、图片、模型与依赖各自适用其许可，不随本仓库获得授权。未附 LICENSE 的参考项目不能视为自动允许公开再分发。

不包含用户照片、视频、凭据、私人路径、模型二进制或会话密钥。技能默认在浏览器本地处理视频，不上传摄像头画面。
