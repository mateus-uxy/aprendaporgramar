import os
import re

p = os.path.join(os.path.dirname(__file__), 'frontend', 'js', 'admin.js')

with open(p, 'r', encoding='utf-8') as f:
    c = f.read()

correct_load = '''async function loadUsers() {
    try {
        const users = await api.get("/admin/users");
        const list = document.getElementById("usersList");
        list.innerHTML = "";

        const now = new Date();

        for (let user of users) {
            const tier = user.subscription_tier || "free";
            let daysLeft = "---";
            if (tier !== "free" && user.subscription_expires_at) {
                const expiry = new Date(user.subscription_expires_at);
                daysLeft = Math.ceil((expiry - now) / (1000 * 60 * 60 * 24)) + "d";
            }
            const row = document.createElement("tr");
            row.innerHTML = `
                <td>${user.id}</td>
                <td>${user.email}</td>
                <td>${user.is_admin ? '<span class="badge" style="background:#f87171">ADMIN</span>' : '<span class="badge" style="background:#6366f1">ALUNO</span>'}</td>
                <td>${user.xp} XP</td>
                <td><span class="badge ${tier.toLowerCase()}">${tier.toUpperCase()}</span></td>
                <td>${tier.toLowerCase() === 'free' ? '---' : daysLeft}</td>
                <td>
                    <button class="btn-small btn-primary" onclick="upgradeUser(${user.id})">⚙️ Ajustar</button>
                    <button class="btn-small" onclick="toggleAdmin(${user.id})">⭐ Admin</button>
                </td>
            `;
            list.appendChild(row);
        }
    } catch (err) {
        console.error("Erro ao carregar usuários:", err);
    }
}'''

c = re.sub(r'async function loadUsers\(\).*?\{\n.*?const users = await api\.get\("/admin/users"\);\n.*?const list = document\.getElementById\("usersList"\);\n.*?list\.innerHTML = "";\n\n.*?const now = new Date\(\);\n\n.*?const tier = user\.subscription_tier \|\| "free";\n.*?const row = document\.createElement\("tr"\);\n.*?row\.innerHTML = `\n.*?<td>\$\{user\.id\}</td>\n.*?<td>\$\{user\.email\}</td>\n.*?<td>\$\{user\.is_admin \? \'<span class="badge" style="background:#f87171">ADMIN</span>\' : \'<span class="badge" style="background:#6366f1">ALUNO</span>\'\}</td>\n.*?<td>\$\{user\.xp\} XP</td>\n.*?<td><span class="badge \$\{tier\.toLowerCase\(\)\}">\$\{tier\.toUpperCase\(\)\}</span></td>\n.*?<td>\$\{tier\.toLowerCase\(\) === \'free\' \? \'---\' : daysLeft\}</td>\n.*?<td>\n.*?<button class="btn-small btn-primary" onclick="upgradeUser\(\$\{user\.id\}\)">.*?Ajustar</button>\n.*?<button class="btn-small" onclick="toggleAdmin\(\$\{user\.id\}\)">.*?Admin</button>\n.*?</td>\n.*?`;\n.*?list\.appendChild\(row\);\n.*?} catch \(err\) \{\n.*?console\.error\("Erro ao carregar usu.*?rios:", err\);\n.*?\}\n\}', correct_load, c, flags=re.DOTALL)

with open(p, 'w', encoding='utf-8') as f:
    f.write(c)

print("admin.js fixed")
