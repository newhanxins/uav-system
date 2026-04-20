# Git 常用操作命令指南

> 无人机飞行申请系统 - Git 操作参考手册

---

## 目录

1. [配置](#配置)
2. [SSH 配置](#ssh-配置)
3. [仓库操作](#仓库操作)
4. [基本操作](#基本操作)
5. [分支操作](#分支操作)
6. [合并与变基](#合并与变基)
7. [远程操作](#远程操作)
8. [撤销操作](#撤销操作)
9. [查看历史](#查看历史)
10. [标签管理](#标签管理)
11. [储藏操作](#储藏操作)
12. [常用场景](#常用场景)

---

## 配置

### 全局配置

```bash
# 设置用户名
 git config --global user.name "Your Name"

# 设置邮箱
 git config --global user.email "your.email@example.com"

# 设置默认编辑器
 git config --global core.editor "code --wait"

# 设置默认分支名为 main
 git config --global init.defaultBranch main

# 查看所有配置
 git config --list

# 查看全局配置
 git config --global --list
```

### 项目级配置

```bash
# 进入项目目录后设置（仅当前项目有效）
 cd uav-server
 git config user.name "Project Name"
 git config user.email "project@example.com"
```
### 新仓库简单初始化
```bash
echo "# uav-system" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin git@github.com:username/repo.git
git push -u origin main
```
---
## SSH 配置

## 检查现有 SSH 密钥
```bash
# 检查是否存在 SSH 密钥
ls -al ~/.ssh

# 常见密钥文件：
# id_rsa / id_rsa.pub (RSA 密钥)
# id_ed25519 / id_ed25519.pub (Ed25519 密钥，推荐)
```



### 生成 SSH 密钥

```bash
# 生成 SSH 密钥 RSA 密钥（兼容性更好）
 ssh-keygen -t rsa -b 4096 -C "your.email@example.com"

# 查看公钥
 cat ~/.ssh/id_rsa.pub

# 或者
# 生成 Ed25519 密钥（推荐，更安全快速）
ssh-keygen -t ed25519 -C "your.email@example.com"
# 执行后会提示：
# 1. 输入保存路径（直接回车使用默认路径 ~/.ssh/）
# 2. 输入密码短语（可选，直接回车表示不设置密码）
```

### 启动 SSH Agent 并添加密钥

```bash
# Windows (Git Bash)
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# 如果使用 RSA 密钥
ssh-add ~/.ssh/id_rsa

# Mac/Linux
eval "$(ssh-agent -s)"
ssh-add --apple-use-keychain ~/.ssh/id_ed25519  # Mac 保存到钥匙串
ssh-add ~/.ssh/id_ed25519  # Linux

# 查看已添加的密钥
ssh-add -l
```

### 添加 SSH 密钥到 GitHub 账户
```bash
# Windows (Git Bash)
cat ~/.ssh/id_ed25519.pub | clip

# Mac
pbcopy < ~/.ssh/id_ed25519.pub

# Linux (需要安装 xclip)
xclip -selection clipboard < ~/.ssh/id_ed25519.pub

# 或直接查看并手动复制
cat ~/.ssh/id_ed25519.pub

# 打开 GitHub 设置页面
https://github.com/settings/keys
GitHub:
进入 Settings → SSH and GPG keys → New SSH key
标题：填写描述（如 "Work Laptop"）
粘贴公钥内容
点击 Add SSH key

GitLab:
进入 Settings → SSH Keys → Add new key
粘贴公钥内容
设置过期时间（可选）
点击 Add key
# 新建 SSH 密钥
Title: 自定义名称
Key: 粘贴公钥内容
```
### 测试 SSH 连接

```bash
# GitHub
ssh -T git@github.com
# 成功输出: Hi username! You've successfully authenticated...

# GitLab
ssh -T git@gitlab.com
# 成功输出: Welcome to GitLab, @username!

# Gitee
ssh -T git@gitee.com
# 成功输出: Hi username! You've successfully authenticated...

# Azure DevOps
ssh -T git@ssh.dev.azure.com
# 成功输出: remote: Shell access is not supported.
```
### 切换远程仓库为 SSH
```bash
# 查看当前远程地址
git remote -v

# 从 HTTPS 切换到 SSH（以 GitHub 为例）
git remote set-url origin git@github.com:username/repo.git

# 或先删除再添加
git remote remove origin
git remote add origin git@github.com:username/repo.git

# 验证修改
git remote -v
# 应该显示: origin  git@github.com:username/repo.git (fetch)
#           origin  git@github.com:username/repo.git (push)
```
### SSH Config 多账户配置
如果需要管理多个 Git 账户，创建或编辑 ~/.ssh/config 文件：
```bash
# 创建/编辑 config 文件
code ~/.ssh/config
```
添加以下配置：
```bash
# GitHub 个人账号
Host github.com-personal
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_personal
    IdentitiesOnly yes

# GitHub 工作账号
Host github.com-work
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_work
    IdentitiesOnly yes

# GitLab
Host gitlab.com
    HostName gitlab.com
    User git
    IdentityFile ~/.ssh/id_ed25519_gitlab
    IdentitiesOnly yes

# Gitee
Host gitee.com
    HostName gitee.com
    User git
    IdentityFile ~/.ssh/id_ed25519_gitee
    IdentitiesOnly yes

# 自定义端口（如果 SSH 不是默认 22 端口）
Host custom-git-server
    HostName git.example.com
    User git
    Port 2222
    IdentityFile ~/.ssh/id_ed25519_custom

```
重要说明：
- Host: 自定义的别名，用于区分不同的账户
- HostName: 实际的服务器地址
- User: SSH 用户名（Git 平台统一为 git）
- IdentityFile: 指定使用的私钥文件路径
- IdentitiesOnly yes: 强制只使用配置的密钥，避免使用默认密钥
### 生成多账号 SSH 密钥
```bash
# 为不同账户生成独立的 SSH 密钥（使用 Ed25519）
ssh-keygen -t ed25519 -C "personal@email.com" -f ~/.ssh/id_ed25519_personal
ssh-keygen -t ed25519 -C "work@email.com" -f ~/.ssh/id_ed25519_work
ssh-keygen -t ed25519 -C "gitlab@email.com" -f ~/.ssh/id_ed25519_gitlab

# 或使用 RSA 密钥（兼容性更好）
ssh-keygen -t rsa -b 4096 -C "personal@email.com" -f ~/.ssh/id_rsa_personal
ssh-keygen -t rsa -b 4096 -C "work@email.com" -f ~/.ssh/id_rsa_work
ssh-keygen -t rsa -b 4096 -C "gitlab@email.com" -f ~/.ssh/id_rsa_gitlab

# 将所有密钥添加到 ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519_personal
ssh-add ~/.ssh/id_ed25519_work
ssh-add ~/.ssh/id_ed25519_gitlab

# 查看已添加的密钥
ssh-add -l
```
复制各账户公钥
```bash
# Windows (Git Bash)
cat ~/.ssh/id_ed25519_personal.pub | clip   # 复制到剪贴板
cat ~/.ssh/id_ed25519_work.pub | clip
cat ~/.ssh/id_ed25519_gitlab.pub | clip

# Mac
pbcopy < ~/.ssh/id_ed25519_personal.pub
pbcopy < ~/.ssh/id_ed25519_work.pub
pbcopy < ~/.ssh/id_ed25519_gitlab.pub

# Linux
xclip -selection clipboard < ~/.ssh/id_ed25519_personal.pub
xclip -selection clipboard < ~/.ssh/id_ed25519_work.pub
xclip -selection clipboard < ~/.ssh/id_ed25519_gitlab.pub

# 或直接查看并手动复制
cat ~/.ssh/id_ed25519_personal.pub
cat ~/.ssh/id_ed25519_work.pub
cat ~/.ssh/id_ed25519_gitlab.pub
```
为不同仓库配置不同的用户信息
如果不同账户需要使用不同的用户名和邮箱，可以在项目级别配置：
```bash
# 进入个人项目目录
cd ~/projects/personal-project
git config user.name "Personal Name"
git config user.email "personal@email.com"

# 进入工作项目目录
cd ~/projects/work-project
git config user.name "Work Name"
git config user.email "work@email.com"

# 查看当前项目的配置
git config user.name
git config user.email
```

使用示例：
```bash
# 克隆 GitHub 个人账号仓库
git clone git@github.com-personal:username/repo.git

# 克隆 GitHub 工作账号仓库
git clone git@github.com-work:username/repo.git

# 克隆 GitLab 仓库
git clone git@gitlab.com:username/repo.git

# 克隆 Gitee 仓库
git clone git@gitee.com:username/repo.git

# 克隆自定义端口仓库
git clone git@custom-git-server:username/repo.git

# 修改已有仓库的远程地址
git remote set-url origin git@github.com-work:username/repo.git

# 测试特定配置的连接
ssh -T git@github.com-personal
```
### SSH 常见问题排查
1. 检查 SSH 配置文件是否正确：`cat ~/.ssh/config`
2. 检查 SSH 密钥是否存在：`ls -al ~/.ssh`
3. 检查 SSH 密钥权限：`chmod 600 ~/.ssh/id_ed25519_work`
4. 检查 SSH 代理是否启动：`eval "$(ssh-agent -s)"`
5. 添加 SSH 密钥到 SSH 代理：`ssh-add ~/.ssh/id_ed25519_work`
6. 检查 SSH 代理中的密钥：`ssh-add -l`
```bash
# 检查 SSH 密钥权限（Linux/Mac）
chmod 700 ~/.ssh
chmod 600 ~/.ssh/id_ed25519
chmod 644 ~/.ssh/id_ed25519.pub
chmod 644 ~/.ssh/known_hosts

# 查看详细连接信息（调试模式）
ssh -vT git@github.com
ssh -vvT git@github.com  # 更详细的调试信息

# 检查 ssh-agent 是否运行
ssh-add -l

# 重新添加密钥
ssh-add ~/.ssh/id_ed25519

# 清除 known_hosts 中的旧记录（如果主机密钥变化）
ssh-keygen -R github.com

# 测试网络连接
telnet github.com 22
# 或
nc -vz github.com 22

# 检查防火墙/代理设置
# 如果公司网络阻止 SSH，可能需要配置代理
```
## 仓库操作

### 创建仓库

```bash
# 在当前目录初始化新仓库
 git init

# 克隆远程仓库
 git clone https://github.com/username/repo.git

# 克隆指定分支
 git clone -b branch-name https://github.com/username/repo.git

# 克隆到指定目录
 git clone https://github.com/username/repo.git my-folder
```

### 查看仓库状态

```bash
# 查看工作区状态
 git status

# 查看简洁状态
 git status -s

# 查看远程仓库地址
 git remote -v
```

---

## 基本操作

### 添加文件到暂存区

```bash
# 添加单个文件
 git add filename.txt

# 添加多个文件
 git add file1.txt file2.txt

# 添加所有修改的文件
 git add .

# 添加所有修改和删除的文件（不包括新文件）
 git add -u

# 交互式添加
 git add -i
```

### 提交更改

```bash
# 基本提交
 git commit -m "提交信息"

# 提交并添加所有修改的文件（跳过 git add）
 git commit -am "提交信息"

# 修改最后一次提交
 git commit --amend -m "新的提交信息"

# 修改最后一次提交但不修改信息
 git commit --amend --no-edit
```

### 删除文件

```bash
# 删除工作区和暂存区的文件
 git rm filename.txt

# 只删除暂存区，保留工作区文件
 git rm --cached filename.txt

# 强制删除
 git rm -f filename.txt
```

### 重命名文件

```bash
# 重命名文件
 git mv old-name.txt new-name.txt
```

---

## 分支操作

### 查看分支

```bash
# 查看本地分支
 git branch

# 查看远程分支
 git branch -r

# 查看所有分支（本地和远程）
 git branch -a

# 查看分支详细信息（最后提交）
 git branch -v

# 查看已合并到当前分支的分支
 git branch --merged

# 查看未合并到当前分支的分支
 git branch --no-merged
```

### 创建分支

```bash
# 创建新分支
 git branch new-branch

# 创建并切换到新分支
 git checkout -b new-branch

# 或（Git 2.23+ 推荐）
 git switch -c new-branch

# 基于远程分支创建本地分支
 git checkout -b feature-branch origin/feature-branch

# 基于指定提交创建分支
 git branch new-branch commit-hash
```

### 切换分支

```bash
# 切换到已有分支
 git checkout branch-name

# 或（Git 2.23+ 推荐）
 git switch branch-name

# 切换到上一个分支
 git checkout -

# 创建并切换（同上）
 git checkout -b new-branch
```

### 删除分支

```bash
# 删除已合并的分支
 git branch -d branch-name

# 强制删除未合并的分支
 git branch -D branch-name

# 删除远程分支
 git push origin --delete branch-name

# 或
 git push origin :branch-name
```

### 重命名分支

```bash
# 重命名当前分支
 git branch -m new-name

# 重命名指定分支
 git branch -m old-name new-name
# 强制重命名当前分支为 main‌ 的命令 -M‌：是 --move --force 的缩写 Force (强制)‌：表示如果目标名称（即 main）已经存在，则直接覆盖原有的分支，而不会报错或拒绝执行。相比之下，小写的 -m 参数在目标分支已存在时会停止操作并提示错误
git branch -M main

```

---

## 合并与变基

### 合并分支

```bash
# 切换到目标分支
 git checkout main

# 合并指定分支到当前分支
 git merge feature-branch

# 合并并创建合并提交（即使可以快进）
 git merge --no-ff feature-branch

# 取消合并
 git merge --abort
```

### 变基（Rebase）

```bash
# 将当前分支变基到 main
 git rebase main

# 交互式变基（修改提交历史）
 git rebase -i HEAD~3

# 继续变基（解决冲突后）
 git rebase --continue

# 跳过当前提交
 git rebase --skip

# 取消变基
 git rebase --abort
```

### 挑选提交（Cherry-pick）

```bash
# 将指定提交应用到当前分支
 git cherry-pick commit-hash

# 挑选多个提交
 git cherry-pick hash1 hash2 hash3

# 挑选并继续
 git cherry-pick --continue

# 取消挑选
 git cherry-pick --abort
```

---

## 远程操作

### 查看远程仓库

```bash
# 查看远程仓库
 git remote

# 查看详细信息
 git remote -v

# 查看指定远程仓库信息
 git remote show origin
```

### 添加远程仓库

```bash
# 添加远程仓库
 git remote add origin https://github.com/username/repo.git

# 修改远程仓库地址
 git remote set-url origin https://github.com/username/new-repo.git

# 重命名远程仓库
 git remote rename old-name new-name

# 删除远程仓库
 git remote remove origin
```

### 推送代码

```bash
# 推送到远程仓库
 git push origin main

# 首次推送并建立关联
 git push -u origin main

# 强制推送（谨慎使用）
 git push -f origin main

# 推送所有分支
 git push --all origin

# 推送标签
 git push origin tag-name

# 推送所有标签
 git push origin --tags
```

### 拉取代码

```bash
# 拉取并合并远程分支
 git pull origin main

# 拉取但不合并
 git fetch origin

# 拉取所有远程分支
 git fetch --all

# 拉取并变基
 git pull --rebase origin main
```

### 同步远程分支

```bash
# 获取远程分支列表
 git fetch origin

# 基于远程分支创建本地分支
 git checkout -b feature origin/feature

# 或
 git switch -c feature origin/feature

# 删除本地已不存在的远程分支引用
 git remote prune origin
```

---

## 撤销操作

### 撤销工作区修改

```bash
# 撤销单个文件的修改
 git checkout -- filename.txt

# 或（Git 2.23+ 推荐）
 git restore filename.txt

# 撤销所有文件的修改
 git checkout -- .

# 或
 git restore .
```

### 撤销暂存区

```bash
# 将文件从暂存区移回工作区
 git reset HEAD filename.txt

# 或（Git 2.23+ 推荐）
 git restore --staged filename.txt

# 撤销所有暂存
 git reset HEAD .

# 或
 git restore --staged .
```

### 撤销提交

```bash
# 软重置（保留修改，回到暂存区）
 git reset --soft HEAD~1

# 混合重置（保留修改，回到工作区）
 git reset --mixed HEAD~1

# 硬重置（丢弃修改，危险操作）
 git reset --hard HEAD~1

# 重置到指定提交
 git reset --hard commit-hash

# 查看所有操作记录（用于找回）
 git reflog
```

### 撤销合并

```bash
# 合并后想撤销
 git reset --hard HEAD~1

# 或如果已经推送，创建反向提交
 git revert -m 1 merge-commit-hash
```

---

## 查看历史

### 日志查看

```bash
# 基本日志
 git log

# 简洁格式
 git log --oneline

# 图形化显示分支
 git log --oneline --graph --all

# 查看文件修改历史
 git log -p filename.txt

# 查看统计信息
 git log --stat

# 查看最近 N 条
 git log -n 5

# 查看指定作者的提交
 git log --author="username"

# 查看指定日期的提交
 git log --since="2024-01-01" --until="2024-12-31"

# 格式化输出
 git log --pretty=format:"%h - %an, %ar : %s"
```

### 查看差异

```bash
# 查看工作区与暂存区的差异
 git diff

# 查看暂存区与最新提交的差异
 git diff --cached

# 查看指定文件的差异
 git diff filename.txt

# 查看指定提交的差异
 git diff commit1 commit2

# 查看指定提交的修改内容
 git show commit-hash
```

### 查看指定文件历史

```bash
# 查看文件修改历史
 git log --follow -p filename.txt

# 查看谁修改了文件
 git blame filename.txt
```

---

## 标签管理

### 创建标签

```bash
# 创建轻量标签
 git tag v1.0.0

# 创建附注标签
 git tag -a v1.0.0 -m "版本 1.0.0"

# 基于指定提交创建标签
 git tag -a v1.0.0 commit-hash -m "版本 1.0.0"
```

### 查看标签

```bash
# 查看所有标签
 git tag

# 查看标签详情
 git show v1.0.0

# 按模式查看标签
 git tag -l "v1.*"
```

### 推送标签

```bash
# 推送单个标签
 git push origin v1.0.0

# 推送所有标签
 git push origin --tags
```

### 删除标签

```bash
# 删除本地标签
 git tag -d v1.0.0

# 删除远程标签
 git push origin --delete tag v1.0.0
```

---

## 储藏操作

### 储藏修改

```bash
# 储藏当前修改
 git stash

# 储藏并添加描述
 git stash push -m "描述信息"

# 储藏包括未跟踪的文件
 git stash -u

# 储藏包括被忽略的文件
 git stash -a
```

### 查看储藏列表

```bash
# 查看储藏列表
 git stash list

# 查看储藏详情
 git stash show

# 查看储藏的详细差异
 git stash show -p
```

### 恢复储藏

```bash
# 恢复最近储藏并删除
 git stash pop

# 恢复最近储藏但不删除
 git stash apply

# 恢复指定储藏
 git stash apply stash@{2}

# 恢复指定储藏并删除
 git stash pop stash@{2}
```

### 删除储藏

```bash
# 删除最近储藏
 git stash drop

# 删除指定储藏
 git stash drop stash@{2}

# 删除所有储藏
 git stash clear
```

---

## 常用场景

### 场景1：日常开发流程

```bash
# 1. 获取最新代码
 git pull origin main

# 2. 创建功能分支
 git checkout -b feature/login

# 3. 开发并提交
 git add .
 git commit -m "feat: 添加登录功能"

# 4. 推送到远程
 git push -u origin feature/login

# 5. 创建 Pull Request 合并到 main

# 6. 合并后删除本地分支
 git checkout main
 git pull origin main
 git branch -d feature/login
```

### 场景2：修复紧急 Bug

```bash
# 1. 保存当前工作
 git stash

# 2. 切换到生产分支
 git checkout main

# 3. 创建修复分支
 git checkout -b hotfix/bug-fix

# 4. 修复并提交
 git add .
 git commit -m "fix: 修复紧急bug"

# 5. 推送并合并
 git push origin hotfix/bug-fix

# 6. 回到之前的工作
 git checkout feature-branch
 git stash pop
```

### 场景3：代码回滚

```bash
# 查看提交历史
 git log --oneline

# 方式1：软回滚（保留修改）
 git reset --soft HEAD~1

# 方式2：创建反向提交（推荐，不会丢失历史）
 git revert commit-hash

# 方式3：硬回滚（丢弃修改，危险）
 git reset --hard commit-hash
```

### 场景4：合并多个提交

```bash
# 查看最近3个提交
 git log --oneline -3

# 交互式变基
 git rebase -i HEAD~3

# 在编辑器中修改 pick 为 squash 或 s
# pick abc1234 第一个提交
# squash def5678 第二个提交
# squash ghi9012 第三个提交

# 保存并退出，编辑合并后的提交信息
```

### 场景5：同步 Fork 的仓库

```bash
# 添加上游仓库
 git remote add upstream https://github.com/original/repo.git

# 获取上游更新
 git fetch upstream

# 切换到主分支
 git checkout main

# 合并上游更新
 git merge upstream/main

# 推送到自己的仓库
 git push origin main
```

---

## 常用别名配置

```bash
# 添加别名
 git config --global alias.st status
 git config --global alias.co checkout
 git config --global alias.br branch
 git config --global alias.ci commit
 git config --global alias.lg "log --oneline --graph --all"

# 使用别名
 git st      # git status
 git co main # git checkout main
 git lg      # 图形化日志
```

---

## 注意事项

1. **不要修改已推送的提交历史**：使用 `git push -f` 会覆盖远程历史，影响团队协作

2. **提交前检查**：使用 `git diff --cached` 查看即将提交的内容

3. **写有意义的提交信息**：遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范

4. **经常拉取更新**：开发前 `git pull` 避免冲突

5. **重要操作前备份**：使用 `git stash` 或创建临时分支

---

*文档版本: v1.0.0*  
*最后更新: 2026-04-17*
