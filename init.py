"""Your kelpye configuration: kelpye runs activate(api) when it starts, and
again on M-x reload-config.

activate enables the bundled Plugins, binds the keys each one offers (under
the SPC leader, in evil's normal and visual states) and merges the agent
permissions each one offers; then come my own keys and overrides. Later
binds and settings win; describe-setting, describe-key and describe-plugins
say where a value or key came from.

Keys below are ported from ~/.config/emacs/lisp/init-keys.el. Commented-out
binds need a kelpye command that doesn't exist yet: each has a TODO.
"""

from __future__ import annotations

from kelpye.interfaces.core_defaults import CORE_AGENT_PERMISSIONS, CORE_KEYBINDS, CORE_LEADER_KEYBINDS
from kelpye.interfaces.core_settings import AGENT_PERMISSIONS
from kelpye.interfaces.runtime.plugin import UserApi
from kelpye.interfaces.ui.keymap import KeyBind, KeyPrefix, key_prefix
from kelpye_core_plugins import (
    AgentPlugin,
    BufferlinePlugin,
    CompletionPlugin,
    EditingPlugin,
    EvilPlugin,
    FileSyncPlugin,
    FindAndPickPlugin,
    ImagePlugin,
    PrettyviewPlugin,
    ReplPlugin,
    SyntaxPlugin,
    TerminalPlugin,
    ThemePlugin,
    WhichKeyPlugin,
)
from kelpye_core_plugins.evil.interfaces import NORMAL, VISUAL
from kelpye_core_plugins.terminal.interfaces import TERMINAL, TERMINAL_TYPE

PLUGINS = (
    EditingPlugin,
    EvilPlugin,
    WhichKeyPlugin,
    CompletionPlugin,
    AgentPlugin,
    FindAndPickPlugin,
    ReplPlugin,
    ImagePlugin,
    FileSyncPlugin,
    TerminalPlugin,
    BufferlinePlugin,
    PrettyviewPlugin,
    ThemePlugin,
    SyntaxPlugin,
)

# Leader keys (normal and visual), relative to SPC.
LEADER = (
    # project (telescope)
    KeyPrefix("p", "project"),
    KeyBind("p f", "findandpick-files"),
    KeyBind("p s", "findandpick-live-grep"),

    # buffers (SPC b b is findandpick-buffers, from FindAndPickPlugin)
    KeyBind("b q", "kill-buffer"),

    # sessions (persistence)
    # TODO: implement sessions. Note SPC s is the "search" prefix
    # (SPC s s = findandpick-lines, SPC s c = evil-search-clear);
    # pick a different prefix or move those before enabling these.
    # KeyBind("S", "session-load"),            # load last session
    # KeyPrefix("s", "session"),
    # KeyBind("s L", "session-select"),        # select session to load
    # KeyBind("s s", "session-stop"),          # kill current session

    # copy related commands
    # TODO: implement a command that copies the current Buffer's file path to the clipboard.
    # KeyBind("f c", "copy-file-path"),

    # LSP
    # TODO: implement LSP support (call hierarchy, references, symbols,
    # definitions, implementations, type definitions, diagnostics).
    # KeyPrefix("j", "lsp"),
    # KeyBind("j o", "lsp-outgoing-calls"),
    # KeyBind("j i", "lsp-incoming-calls"),
    # KeyBind("j r", "lsp-references"),
    # KeyBind("j s", "findandpick-document-symbols"),
    # KeyBind("j w", "findandpick-workspace-symbols"),
    # KeyBind("j d", "lsp-goto-definition"),
    # KeyBind("j I", "lsp-goto-implementation"),
    # KeyBind("j t", "lsp-goto-type-definition"),
    # KeyBind("j e", "findandpick-diagnostics"),

    # debugging (dap)
    # TODO: implement a debug adapter (DAP) client.
    # KeyPrefix("d", "debug"),
    # KeyBind("d b", "dap-breakpoint-toggle"),
    # KeyBind("d B", "dap-breakpoint-remove-all"),
    # KeyBind("d n", "dap-start"),             # start new debugging session
    # KeyBind("d t", "dap-info"),              # toggle debugging tray
    # KeyBind("d r", "dap-repl"),

    # diagnostics and lists (trouble)
    # TODO: implement diagnostics lists and a toggleable quickfix/error list.
    # KeyPrefix("x", "diagnostics"),
    # KeyBind("x x", "project-diagnostics"),
    # KeyBind("x X", "buffer-diagnostics"),
    # KeyBind("x Q", "error-list-toggle"),
    # TODO: implement a symbols outline (imenu-list) and LSP references.
    # KeyPrefix("c", "code"),
    # KeyBind("c s", "symbols-outline-toggle"),
    # KeyBind("c l", "lsp-references"),

    # which-key
    # TODO: implement a which-key view of the Buffer's mode-local keymaps.
    # KeyBind("?", "which-key-show-mode-keys"),

    # learning (emacs-lesson skill)
    # TODO: implement a command that logs a note about something I couldn't do.
    # KeyBind("h n", "usage-note"),
)

CTRL_LEADER = "C-a"

# Keys that also work inside terminals (bound in normal state and the terminal Keymap).
CTRL_KEYS = (
    # window splits
    KeyBind(f"{CTRL_LEADER} -", "split-view", {"side": "down"}),
    KeyBind(f"{CTRL_LEADER} _", "split-view", {"side": "right"}),
    KeyBind(f"{CTRL_LEADER} z", "toggle-zoom-view"),
    # buffer moving
    KeyBind("<f1>", "previous-buffer"),
    KeyBind("<f2>", "next-buffer"),
)

# Normal-state keys. These replace evil defaults, as in the Emacs config:
# @ (run macro), C-p (line up), and C-j / C-k.
NORMAL_KEYS = (
    # buffer tabs (bufferline)
    KeyBind("!", "previous-buffer"),
    KeyBind("@", "next-buffer"),
    # step through results exported from a picker (quickfix)
    KeyBind("C-j", "findandpick-next-result"),
    KeyBind("C-k", "findandpick-previous-result"),
    # C-o jumps back, so C-p jumps forward
    KeyBind("C-p", "evil-jump", {"steps": 1}),

    # file browser (oil / dired-jump)
    # TODO: implement a directory browser that opens on the current file's directory.
    # KeyBind("_", "dired-jump"),

    # debugging
    # TODO: implement a DAP client (see SPC d above).
    # KeyBind("<f8>", "dap-breakpoint-toggle"),
    # KeyBind("<f9>", "dap-next"),
    # KeyBind("<f10>", "dap-step-in"),
    # KeyBind("<f11>", "dap-step-out"),
    # KeyBind("<f12>", "dap-continue"),

    # terminal: starts *main-term* the first time, then goes to it
    KeyBind("C-;", "terminal-new", {"name": "*main-term*"}),
    # TODO: a Claude Code toggle.
    # KeyBind("C-.", "claude-toggle"),

    # Eval expression under cursor (org / elisp modes)
    # TODO: implement evaluating the Python expression before point.
    # KeyBind("C-s C-o", "eval-last-expression"),
)

# Jumping (flash) and expand-region.
# TODO: implement an avy-style char-timer jump (normal, visual, operator states).
#     KeyBind("s", "jump-char-timer")
# TODO: implement expand / contract selection (expreg).
#     normal + visual: KeyBind("S", "expand-region")
#     visual:          KeyBind("R", "contract-region")

# markdown-mode: SPC m toggled the rendered look.
# TODO: implement markdown rendering and mode-local keymaps.
#     KeyBind("SPC m", "markdown-toggle-markup-hiding")


def activate(api: UserApi) -> None:
    for plugin in PLUGINS:
        api.enable(plugin)
    # Install the missing syntax.languages grammars without asking (digest-checked native code).
    api.enable(SyntaxPlugin, install="auto")

    # Every Plugin's offered keys: leader keys under SPC, the rest as they are.
    defaults = (
        *key_prefix("SPC", (*CORE_LEADER_KEYBINDS, *(b for p in PLUGINS for b in p.leader_keybinds))),
        *CORE_KEYBINDS,
        *(b for p in PLUGINS for b in p.keybinds),
    )
    for state in (NORMAL, VISUAL):
        api.state_keymap(state).bind(*defaults)
        api.state_keymap(state).bind(*key_prefix("SPC", LEADER))
    api.state_keymap(NORMAL).bind(*NORMAL_KEYS, *CTRL_KEYS)
    # The terminal Plugin binds its TERMINAL Keymap at the terminal Buffer Type,
    # so bind there too: otherwise its catch-all default sends the key to the shell.
    api.at(TERMINAL_TYPE).state_keymap(TERMINAL).bind(*CTRL_KEYS)

    # Agent permissions: every Plugin's offered rules, then allow everything else.
    # Exact names still beat "*", so the offered prompt/deny rules keep asking/refusing.
    api.values.update(AGENT_PERMISSIONS, CORE_AGENT_PERMISSIONS)
    for plugin in PLUGINS:
        api.values.update(AGENT_PERMISSIONS, plugin.agent_permissions)
    api.values.update(AGENT_PERMISSIONS, {"*": "allow"})
