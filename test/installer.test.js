'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');
const test = require('node:test');

const cli = path.resolve(__dirname, '..', 'bin', 'wenmai-skills.js');

function runCli(args, env = {}) {
  return spawnSync(process.execPath, [cli, ...args], {
    encoding: 'utf8',
    env: { ...process.env, ...env },
  });
}

test('lists all packaged skills', () => {
  const result = runCli(['list']);
  const skills = result.stdout.trim().split('\n');

  assert.equal(result.status, 0, result.stderr);
  assert.equal(skills.length, 192);
  assert.ok(skills.includes('wenmai-sif-asin-keywords'));
  assert.ok(skills.includes('wenmai-sellersprite'));
  for (const name of [
    'wenmai-damai',
    'wenmai-geekbi-temu',
    'wenmai-keepa-product-detail',
    'wenmai-onebound-1688-item-search',
    'wenmai-patent-inspect',
    'wenmai-sif-ping',
    'wenmai-sorftime-favorite-keyword',
    'wenmai-sorftime-shopee-get-favorite-keyword-dict',
    'wenmai-usage-ai-analysis',
  ]) {
    assert.ok(skills.includes(name), `${name} must be listed`);
  }
  assert.ok(!skills.some((name) => name.startsWith('wenmai-sellersprite-')));
  assert.ok(!skills.some((name) => name.startsWith('wenmai-alpha-')));
  assert.ok(!skills.includes('wenmai-amazon-reviews'));
  assert.ok(!skills.includes('wenmai-damai-quota-status'));
  assert.ok(!skills.includes('wenmai-geekbi-temu-goods-detail'));
});

test('README catalog matches the installable skills', () => {
  const result = runCli(['list']);
  assert.equal(result.status, 0, result.stderr);
  const skills = result.stdout.trim().split('\n');
  const readme = fs.readFileSync(path.join(__dirname, '..', 'README.md'), 'utf8');
  const documented = [...readme.matchAll(/^\| `(wenmai-[a-z0-9-]+\*?)` \|/gm)]
    .flatMap(([, name]) => name.endsWith('*')
      ? skills.filter((skill) => skill.startsWith(name.slice(0, -1)))
      : [name]);
  assert.deepEqual(documented.sort(), skills);
});

test('rejects retired skill names without installing them', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  for (const name of [
    'wenmai-sellersprite-keyword-miner',
    'wenmai-alpha-amazon-reviews-extractor',
    'wenmai-amazon-reviews',
  ]) {
    const result = runCli(['install', name, '--dir', temporaryRoot]);
    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /Unknown skill/);
    assert.ok(!fs.existsSync(path.join(temporaryRoot, name)));
  }
});

test('requires an explicit agent without a custom directory', () => {
  const result = runCli(['install', 'wenmai-sif-asin-keywords']);

  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /--agent is required/);
});

test('installs one skill and protects existing installations', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  const target = path.join(temporaryRoot, 'skills');
  const installArgs = [
    'install',
    'wenmai-sif-asin-keywords',
    '--dir',
    target,
  ];
  const firstInstall = runCli(installArgs);

  assert.equal(firstInstall.status, 0, firstInstall.stderr);
  assert.ok(
    fs.existsSync(path.join(target, 'wenmai-sif-asin-keywords', 'SKILL.md')),
  );

  const protectedInstall = runCli(installArgs);
  assert.notEqual(protectedInstall.status, 0);
  assert.match(protectedInstall.stderr, /already installed/);

  const forcedInstall = runCli([...installArgs, '--force']);
  assert.equal(forcedInstall.status, 0, forcedInstall.stderr);
});

test('installs the SellerSprite collection with its nested resources', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  const skillName = 'wenmai-sellersprite';
  const result = runCli(['install', skillName, '--dir', temporaryRoot]);

  assert.equal(result.status, 0, result.stderr);
  for (const file of [
    'SKILL.md',
    'scripts/query.py',
    'references/tools.zip',
    'modules/asin-detail/MODULE.md',
    'modules/asin-detail/references/api.md',
  ]) {
    assert.deepEqual(
      fs.readFileSync(path.join(temporaryRoot, skillName, file)),
      fs.readFileSync(path.join(__dirname, '..', 'skills', skillName, file)),
      `${file} must be copied intact`,
    );
  }
});

test('installs complete Damai and GeekBI suites, without separate module installations', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  const suites = [
    ['wenmai-damai', 7, 'quota-status'],
    ['wenmai-geekbi-temu', 10, 'goods-detail'],
  ];
  const names = suites.map(([name]) => name);
  const result = runCli(['install', ...names, '--dir', temporaryRoot]);
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(fs.readdirSync(temporaryRoot).sort(), names.sort());

  for (const [name, moduleCount, moduleName] of suites) {
    const installed = path.join(temporaryRoot, name);
    assert.equal(fs.readdirSync(path.join(installed, 'modules')).length, moduleCount);
    for (const file of [
      'SKILL.md',
      'references/api.md',
      `modules/${moduleName}/MODULE.md`,
      `modules/${moduleName}/references/api.md`,
    ]) {
      assert.deepEqual(
        fs.readFileSync(path.join(installed, file)),
        fs.readFileSync(path.join(__dirname, '..', 'skills', name, file)),
        `${name}/${file} must be copied intact`,
      );
    }
  }
});

test('installs all skills', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  const target = path.join(temporaryRoot, 'skills');
  const result = runCli(['install', '--dir', target]);
  const installedSkills = fs
    .readdirSync(target, { withFileTypes: true })
    .filter((entry) => entry.isDirectory());

  assert.equal(result.status, 0, result.stderr);
  assert.equal(installedSkills.length, 192);
});

test('installs into the Codex user directory', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  const result = runCli(
    ['install', 'wenmai-sif-asin-keywords', '--agent', 'codex'],
    { CODEX_HOME: temporaryRoot },
  );

  assert.equal(result.status, 0, result.stderr);
  assert.ok(
    fs.existsSync(
      path.join(temporaryRoot, 'skills', 'wenmai-sif-asin-keywords', 'SKILL.md'),
    ),
  );
});

test('installs into the Wenmai Agent directory', (context) => {
  const temporaryRoot = fs.mkdtempSync(
    path.join(os.tmpdir(), 'wenmai-skills-test-'),
  );
  context.after(() => fs.rmSync(temporaryRoot, { recursive: true, force: true }));

  const result = runCli(
    ['install', 'wenmai-sif-asin-keywords', '--agent', 'wenmai-agent'],
    { WENMAI_SKILLS_DIR: temporaryRoot },
  );

  assert.equal(result.status, 0, result.stderr);
  assert.ok(
    fs.existsSync(
      path.join(temporaryRoot, 'wenmai-sif-asin-keywords', 'SKILL.md'),
    ),
  );
});
