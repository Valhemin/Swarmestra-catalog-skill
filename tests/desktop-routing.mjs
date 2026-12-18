// Exercise a local desktop checkout with a fresh catalog cache and no Electron window.
import assert from 'node:assert/strict'
import { mkdtempSync, readFileSync, readdirSync, rmSync, statSync } from 'node:fs'
import { registerHooks } from 'node:module'
import { tmpdir } from 'node:os'
import { basename, join, resolve } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

if (!process.argv[2]) throw new Error('Usage: node tests/desktop-routing.mjs <desktop-checkout>')
const desktop = resolve(process.argv[2])
const catalog = fileURLToPath(new URL('../', import.meta.url))
const readJson = path => JSON.parse(readFileSync(path, 'utf8'))
const index = readJson(join(catalog, 'index.json'))
const scenarios = readFileSync(join(catalog, 'tests/skill-cases.jsonl'), 'utf8')
  .trim().split(/\r?\n/).map(line => JSON.parse(line))
const load = name => import(pathToFileURL(join(desktop, 'src/main', name + '.mts')).href)

// Only replace the Electron host. Use the app's actual catalog, router and installers.
const host = [
  'export const ipcMain = { handle() {} }',
  'export const app = { isPackaged: false, getAppPath: () => ' + JSON.stringify(desktop) + ' }',
].join('\n')
registerHooks({
  resolve(specifier, context, next) {
    if (specifier === 'electron') {
      return { shortCircuit: true, url: 'data:text/javascript,' + encodeURIComponent(host) }
    }
    return next(specifier, context)
  },
})

process.env.SWARMESTRA_CATALOG = catalog
const { valid, REPO } = await load('catalog')
const { claudeSystemPrompt } = await load('prompt-profile')
const { claudeArgs } = await load('runtime')
const { PROVIDERS } = await load('providers')
const { installSkills, MANIFEST } = await load('roles')
const { registerMainLibrary } = await load('main-library')
const { createChatRoutes } = await load('main-routes')
const { EXT_DEFAULTS, setItem, pinKey } = await load('extensions')
const { parseMarketplaceFeed, MARKETPLACE_URL } = await load('marketplace')

const booking = 'Mình chỉ có ý tưởng làm app đặt lịch cho tiệm tóc, làm giúp mình'
const cases = [
  [booking, 'project-start'],
  ['Tôi muốn làm phần mềm quản lý kho cho cửa hàng', 'project-start'],
  ['Tạo ứng dụng quản lý phòng trọ', 'project-start'],
  ['Mình muốn làm một ứng dụng ghi chú cá nhân', 'project-start'],
  ['Xây dựng sản phẩm từ ý tưởng này giúp mình', 'project-start'],
  ['Can we open the app to customers?', 'production-readiness'],
  ['Ứng dụng đã sẵn sàng đón khách chưa?', 'production-readiness'],
  ['đủ những gì cần thiết khi đưa sản phẩm lên production chưa', 'production-readiness'],
  ['Có thể mở bán cho mọi người chưa?', 'production-readiness'],
  ['Is my app ready to go live?', 'production-readiness'],
  ['Can I ship this build?', 'production-readiness'],
  ['Tracking cho app', 'product-telemetry'],
  ['Làm sao biết khách bỏ bước nào?', 'product-telemetry'],
  ['Có bao nhiêu người đặt lịch thành công?', 'product-telemetry'],
  ['Đo số lượt truy cập website', 'product-telemetry'],
  ['Giám sát lỗi sau phát hành', 'product-telemetry', 'production-readiness'],
  ['Kiểm tra luồng ghi nhận chuyển đổi', 'product-telemetry'],
  ['Thiết lập cảnh báo khi hệ thống gặp sự cố', 'product-telemetry'],
  ['Set up tracking and observability', 'product-telemetry'],
  ['Track signups and conversion events', 'product-telemetry'],
  ['Deploy my website', 'production-readiness'],
  ['Triển khai sản phẩm lên mạng', 'production-readiness'],
  ['Làm app đặt lịch', 'project-start'],
  ['Tôi không biết lập trình, muốn khách đặt bàn trên điện thoại', 'project-start'],
  ['Tạo website bán hàng cho mình', 'project-start'],
  ["Build me a booking app, I don't know how to code", 'project-start'],
  ['I need a website where clients can book appointments', 'project-start'],
  ['Mình không biết cần test gì, bạn tự kiểm tra giúp', 'test-strategy'],
  ['Bạn tự kiểm tra giúp mình', 'test-strategy'],
  ['Can you check everything for me?', 'test-strategy'],
  ['Ứng dụng đã cho khách dùng được chưa?', 'production-readiness'],
  ['Can my customers use it yet?', 'production-readiness'],
  ['Is it safe to launch?', 'production-readiness'],
  ['Khởi tạo dự án mới từ đầu', 'project-start'],
  ['Thiết kế và build dự án mới', 'project-start'],
  ['Scaffold a new app from scratch', 'project-start'],
  ['Chuẩn hóa comment trong code', 'implementation-quality'],
  ['Viết chú thích cho hàm xử lý đơn hàng', 'implementation-quality'],
  ['Review implementation and docstrings', 'implementation-quality'],
  ['Implement the API handler', 'implementation-quality', 'modular-design'],
  ['Sửa lỗi component dùng chung ở hai màn hình', 'modular-design', 'keep-codebase-healthy'],
  ['Tách module dùng chung cho màn hình cài đặt', 'modular-design'],
  ['Chuẩn hóa giao diện', 'modular-design'],
  ['Tối ưu cấu trúc code', 'modular-design'],
  ['Gom các nút dùng chung', 'modular-design'],
  ['Chia lại router', 'modular-design'],
  ['Fix a checkout bug', 'modular-design', 'keep-codebase-healthy'],
  ['Refactor API routes', 'modular-design', 'security-basics'],
  ['Review auth checks', 'security-basics'],
  ['Phân quyền truy cập dữ liệu theo tài khoản', 'security-basics'],
  ['Validate session expiry', 'security-basics'],
  ['Verify CI secrets', 'security-basics'],
  ['Kiểm tra bảo mật app', 'security-basics', 'app-integrity'],
  ['Chống REA cho app 99%', 'app-integrity'],
  ['Chống dịch ngược', 'app-integrity'],
  ['Verify Electron update signing', 'app-integrity'],
  ['Thiết kế kiểm thử cho giỏ hàng', 'test-strategy'],
  ['Viết unit test và E2E', 'test-strategy'],
  ['Test flaky sau retry', 'test-strategy'],
  ['Plan integration tests', 'test-strategy'],
  ['Tự động hóa kiểm thử theo từng loại dự án', 'test-strategy'],
  ['Review test coverage for a mobile app', 'test-strategy'],
  ['Đánh giá sẵn sàng phát hành', 'production-readiness'],
  ['Kiểm tra trước khi lên production', 'production-readiness'],
  ['Check release readiness and rollback', 'production-readiness'],
  ['Prepare a sales email'],
  ['Soạn email cảm ơn khách hàng'],
]

function verifyRules(library, workspace) {
  const rules = new Map(library.allRules().map(rule => [rule.id, rule]))
  for (const row of index.rules) {
    assert.equal(rules.get(row.id)?.name, row.name, row.id)
    assert.equal(rules.get(row.id).defaultOn, row.default === 'on', row.id)
    assert.equal(rules.get(row.id).description, row.description, row.id)
    assert.equal(rules.get(row.id).category, row.category, row.id)
  }
  const prompt = task => library.rulesPrompt(workspace, 'codex', task, workspace)
  const includes = (result, id) => {
    assert.ok(rules.has(id), 'Rule missing from desktop library: ' + id)
    return result.includes(rules.get(id).text)
  }
  for (const [task, ...expected] of cases) {
    const result = prompt(task)
    for (const id of expected) assert.ok(includes(result, id), task + ' missed ' + id)
    if (expected.length === 0) {
      for (const id of ['modular-design', 'app-integrity', 'security-basics', 'project-start', 'implementation-quality', 'test-strategy', 'production-readiness', 'product-telemetry']) {
        assert.ok(!includes(result, id), task + ' unexpectedly included ' + id)
      }
    }
  }
  for (const task of ['Hãy nghĩ ý tưởng marketing cho tiệm tóc', 'Brainstorm a product name', 'Đặt tên sản phẩm']) {
    assert.ok(!includes(prompt(task), 'project-start'), task + ' triggered app setup')
  }
  return (task, id) => includes(prompt(task), id)
}

function verifyInstallations(library, workspace) {
  const roles = library.roles()
  assert.equal(roles.length, index.roles.length)
  const skills = join(workspace, '.claude/skills')
  let installations = 0
  let files = 0
  const exercised = new Set()
  const otherSkills = join(workspace, '.agents/skills')
  for (const expected of index.roles) {
    const role = roles.find(item => item.id === expected.id)
    assert.ok(role, expected.id)
    for (const field of ['name', 'description', 'domain', 'source']) {
      assert.equal(role[field], expected[field], role.id + ' ' + field)
    }
    assert.equal(role.modelTier, expected['model-tier'], role.id)
    const raw = readFileSync(join(catalog, role.id, 'ROLE.md'), 'utf8').replaceAll('\r\n', '\n')
    assert.equal(role.prompt, raw.slice(raw.indexOf('\n---\n') + 5).trim(), role.id)
    assert.deepEqual(role.skillDirs.map(dir => basename(dir)).sort(), [...expected.skills].sort())
    installSkills(role, workspace)
    const prompts = scenarios.filter(scenario => scenario.role === role.id)
    library.applyForOtherCli(workspace, workspace, prompts[0]?.prompt ?? role.name, role)
    const otherInstalled = readdirSync(otherSkills, { withFileTypes: true })
      .filter(item => item.isDirectory()).map(item => item.name)
    assert.deepEqual(otherInstalled.sort(), [...expected.skills].sort(), role.id)
    for (const { skill, prompt, near_miss } of prompts) {
      for (const text of [prompt, near_miss]) {
        const available = library.skillGate(expected.skills, workspace, workspace, text, role,
          new Set(role.skillDirs.map(dir => basename(dir))))
        assert.ok(available.has(skill), role.id + ' cannot access ' + skill)
      }
      exercised.add(skill)
    }
    const manifest = readJson(join(skills, MANIFEST))
    assert.equal(manifest.role, role.id)
    assert.deepEqual([...manifest.skills].sort(), [...expected.skills].sort())
    const installed = readdirSync(skills, { withFileTypes: true })
      .filter(item => item.isDirectory()).map(item => item.name)
    assert.deepEqual(installed.sort(), [...expected.skills].sort(), role.id)
    for (const directory of role.skillDirs) {
      installations++
      for (const file of readdirSync(directory, { recursive: true })) {
        const source = join(directory, file)
        if (!statSync(source).isFile()) continue
        const target = join(skills, basename(directory), file)
        const copy = join(otherSkills, basename(directory), file)
        const contents = readFileSync(source)
        assert.ok(contents.equals(readFileSync(target)), target)
        assert.ok(contents.equals(readFileSync(copy)), copy)
        files++
      }
    }
  }
  assert.deepEqual([...exercised].sort(), Object.keys(index.skills).sort())
  const developer = roles.find(role => role.id === 'frontend-developer')
  installSkills(developer, workspace)
  library.applyForOtherCli(workspace, workspace, 'Sửa lỗi component', developer)
  for (const directory of developer.skillDirs) {
    const installed = join(workspace, '.agents/skills', basename(directory), 'SKILL.md')
    assert.ok(readFileSync(installed).equals(readFileSync(join(directory, 'SKILL.md'))), installed)
  }
  const builder = roles.find(role => role.id === 'fullstack-developer')
  installSkills(builder, workspace)
  library.applyForOtherCli(workspace, workspace, booking, builder)
  const active = join(workspace, '.agents/skills')
  for (const resource of [
    'idea-to-app/SKILL.md', 'idea-to-app/references/booking.md', 'idea-to-app/references/product-validation.md',
    'project-foundation/SKILL.md', 'secure-implementation/SKILL.md',
    'test-case-planning/scripts/check_suite.py', 'release-readiness/scripts/check_evidence.py',
    'production-readiness/references/rollout.md', 'production-readiness/references/deployment.md',
    'product-telemetry/scripts/check_tracking.py', 'product-telemetry/references/verification.md',
  ]) {
    const original = join(catalog, '_shared/skills', resource)
    assert.ok(readFileSync(join(active, resource)).equals(readFileSync(original)), resource)
  }
  return { roles: roles.length, installations, files, scenarioPairs: exercised.size }
}

async function verifyProviderHandoff(library, workspace) {
  const role = library.roles().find(item => item.id === 'fullstack-developer')
  const rule = library.allRules().find(item => item.id === 'project-start')
  const clients = new Set([...Object.keys(PROVIDERS), 'gemini', 'github-copilot-cli', 'antigravity-acp'])
  for (const id of clients) {
    const cwd = mkdtempSync(join(workspace, 'client-'))
    installSkills(role, cwd)
    await library.applyExtensions(cwd, cwd, id, role, false, booking)
    const prefix = id === 'claude' ? '.claude' : '.agents'
    const installed = join(cwd, prefix, 'skills', 'idea-to-app', 'SKILL.md')
    assert.ok(readFileSync(installed, 'utf8').includes(index.skills['idea-to-app']), id)
    const prompt = library.rulesPrompt(cwd, id, booking, cwd)
    if (id === 'claude') {
      assert.equal(prompt, '')
      const systemPrompt = claudeSystemPrompt({ role: role.prompt, safety: 'Respect the requested scope.' })
      const args = claudeArgs({ mode: 'ask', systemPrompt, rulesFile: join(cwd, '.claude', library.RULES_FILE) })
      const position = args.indexOf('--append-system-prompt')
      assert.ok(position >= 0)
      assert.ok(args[position + 1].includes(role.prompt))
      assert.ok(args[position + 1].includes(rule.text))
    } else {
      assert.ok(prompt.includes(rule.text), id + ' missed project-start')
    }
  }
  return clients.size
}

const scratch = mkdtempSync(join(tmpdir(), 'catalog-desktop-'))
const workspace = mkdtempSync(join(scratch, 'project-'))
const routes = createChatRoutes({ routeDir: () => scratch })
try {
  assert.equal(REPO, 'Valhemin/Swarmestra-catalog-skill')
  assert.equal(MARKETPLACE_URL, 'https://raw.githubusercontent.com/' + REPO + '/main/marketplace.json')
  assert.ok(valid(catalog))
  const feed = readJson(join(catalog, 'marketplace.json'))
  assert.equal(parseMarketplaceFeed(feed).length, feed.packs.length)
  let settings = EXT_DEFAULTS()
  const library = registerMainLibrary({
    ...routes,
    dataDir: () => scratch,
    catalogCacheDir: () => scratch,
    isPackaged: () => false,
    getSettings: () => ({ roleDirs: [], sources: [] }),
    getExt: () => settings,
    exclude: () => {},
  })
  const results = verifyInstallations(library, workspace)
  process.env.SWARMESTRA_E2E = '1'
  process.env.SWARMESTRA_FAKE_CLAUDE = '1'
  const providerHandoffs = await verifyProviderHandoff(library, scratch)
  const selected = verifyRules(library, workspace)
  settings = setItem(settings, pinKey('rule:modular-design'), true, workspace)
  assert.ok(selected('Prepare a sales email', 'modular-design'), 'pinned rule missing')
  settings = setItem(settings, 'rule:modular-design', false, workspace)
  assert.ok(!selected('Refactor API routes', 'modular-design'), 'workspace opt-out ignored')
  console.log('Desktop catalog OK', { ...results, providerHandoffs, tasks: cases.length, overrides: 2 })
} finally {
  routes.clearSaveTimer()
  rmSync(scratch, { recursive: true, force: true })
}
