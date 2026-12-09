import React, { useState } from 'react';
import { Link } from 'react-router';
import { Card } from '../components/ui';

const LANGUAGE_TABS = [
  { key: 'python', label: 'Python' },
  { key: 'javascript', label: 'JavaScript' },
  { key: 'cpp', label: 'C++' },
];

const EXAMPLES_BY_LANGUAGE = {
  python: {
    readNumber: `import sys

data = sys.stdin.read().strip()
n = int(data)
print(n * 2)`,
    readText: `import sys

name = sys.stdin.read().strip()
print(f"Hello, {name}")`,
    readMultiple: `import sys

tokens = sys.stdin.read().split()
a = int(tokens[0])
b = int(tokens[1])
print(a + b)`,
    printing: `print("YES")
print(42)`,
  },
  javascript: {
    readNumber: `const fs = require('fs');

const data = fs.readFileSync(0, 'utf8').trim();
const n = Number(data);
console.log(n * 2);`,
    readText: `const fs = require('fs');

const name = fs.readFileSync(0, 'utf8').trim();
console.log(\`Hello, \${name}\`);`,
    readMultiple: `const fs = require('fs');

const tokens = fs.readFileSync(0, 'utf8').trim().split(/\\s+/);
const a = Number(tokens[0]);
const b = Number(tokens[1]);
console.log(a + b);`,
    printing: `console.log("YES");
console.log(42);`,
  },
  cpp: {
    readNumber: `#include <iostream>
using namespace std;

int main() {
    long long n;
    cin >> n;
    cout << n * 2 << "\\n";
    return 0;
}`,
    readText: `#include <iostream>
#include <string>
using namespace std;

int main() {
    string line;
    getline(cin, line);
    cout << "Hello, " << line << "\\n";
    return 0;
}`,
    readMultiple: `#include <iostream>
using namespace std;

int main() {
    long long a, b;
    cin >> a >> b;
    cout << a + b << "\\n";
    return 0;
}`,
    printing: `cout << "YES" << "\\n";
cout << 42 << "\\n";`,
  },
};

const COMMON_MISTAKES = [
  {
    title: 'Printing extra helper text or input prompts',
    description:
      'Automated tests compare your exact output character by character. Never print "Enter a number:" or "Answer: " unless the problem specifically asks for it.',
  },
  {
    title: 'Forgetting to convert text input into a number',
    description:
      'Input from standard input arrives as text. In Python and JavaScript, wrap numbers with int(...) or Number(...) so "10" + "5" does not become "105".',
  },
  {
    title: 'Leaving trailing spaces or wrong casing',
    description:
      'Always use .trim() / .strip() when reading full input so extra newlines or spaces at the end of a test file do not affect string comparisons, and match exact casing like YES vs Yes.',
  },
];

export function InputOutputGuidePage() {
  const [selectedLang, setSelectedLang] = useState('python');
  const snippets = EXAMPLES_BY_LANGUAGE[selectedLang];

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-surface-border pb-6">
        <div className="space-y-2">
          <Link
            to="/learn/python"
            className="inline-flex items-center gap-1.5 text-sm text-brand-400 hover:text-brand-300"
          >
            <span aria-hidden="true">←</span>
            <span>Back to Roadmap</span>
          </Link>
          <div className="flex items-center gap-2">
            <span className="text-2xl" aria-hidden="true">📘</span>
            <h1 className="text-3xl font-bold text-slate-100">Input &amp; Output Guide</h1>
          </div>
          <p className="text-slate-400">
            Learn how SkillForge passes test cases to your program and checks your printed output.
          </p>
        </div>

        <div
          className="inline-flex rounded-xl bg-surface-card border border-surface-border p-1 self-start"
          role="group"
          aria-label="Language guide switcher"
        >
          {LANGUAGE_TABS.map((tab) => {
            const active = selectedLang === tab.key;
            return (
              <button
                key={tab.key}
                type="button"
                onClick={() => setSelectedLang(tab.key)}
                aria-pressed={active}
                className={`px-4 py-2 rounded-lg text-sm font-semibold transition-colors ${
                  active
                    ? 'bg-brand-600 text-white shadow-sm'
                    : 'text-slate-400 hover:text-slate-100'
                }`}
              >
                {tab.label}
              </button>
            );
          })}
        </div>
      </div>

      {/* What I/O Means */}
      <Card className="p-6 space-y-3">
        <div className="flex items-center gap-2 text-lg font-semibold text-slate-100">
          <span aria-hidden="true">⌨️</span>
          <h2>What Are Standard Input and Output?</h2>
        </div>
        <p className="text-sm text-slate-300 leading-relaxed">
          Every challenge runs your program against hidden and sample test cases. Each test case feeds text into{' '}
          <strong className="text-slate-100">standard input (stdin)</strong>, and the judge checks what your program writes to{' '}
          <strong className="text-slate-100">standard output (stdout)</strong> against the expected answer.
        </p>
      </Card>

      {/* Code Sections */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        <Card className="p-5 space-y-3">
          <div className="flex items-center gap-2 font-semibold text-slate-100">
            <span aria-hidden="true">🔢</span>
            <h3>1. Reading a Number</h3>
          </div>
          <pre className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200 overflow-x-auto">
            {snippets.readNumber}
          </pre>
        </Card>

        <Card className="p-5 space-y-3">
          <div className="flex items-center gap-2 font-semibold text-slate-100">
            <span aria-hidden="true">📝</span>
            <h3>2. Reading Text</h3>
          </div>
          <pre className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200 overflow-x-auto">
            {snippets.readText}
          </pre>
        </Card>

        <Card className="p-5 space-y-3">
          <div className="flex items-center gap-2 font-semibold text-slate-100">
            <span aria-hidden="true">📥</span>
            <h3>3. Reading Multiple Values</h3>
          </div>
          <pre className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200 overflow-x-auto">
            {snippets.readMultiple}
          </pre>
        </Card>

        <Card className="p-5 space-y-3">
          <div className="flex items-center gap-2 font-semibold text-slate-100">
            <span aria-hidden="true">📤</span>
            <h3>4. Printing the Answer</h3>
          </div>
          <pre className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200 overflow-x-auto">
            {snippets.printing}
          </pre>
        </Card>
      </div>

      {/* Common Mistakes */}
      <Card className="p-6 space-y-4 border border-amber-500/30 bg-amber-500/5">
        <div className="flex items-center gap-2 text-lg font-semibold text-amber-300">
          <span aria-hidden="true">⚠️</span>
          <h2>Common Mistakes to Avoid</h2>
        </div>
        <ul className="space-y-3">
          {COMMON_MISTAKES.map((mistake) => (
            <li key={mistake.title} className="space-y-1">
              <div className="text-sm font-semibold text-slate-100">{mistake.title}</div>
              <p className="text-sm text-slate-400">{mistake.description}</p>
            </li>
          ))}
        </ul>
      </Card>

      <div className="flex justify-end">
        <Link
          to="/problems"
          className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-500 text-white text-sm font-semibold transition-colors"
        >
          Browse Challenges
        </Link>
      </div>
    </div>
  );
}
export default InputOutputGuidePage;
