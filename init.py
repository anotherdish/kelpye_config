"""Your kelpye configuration: kelpye runs activate(api) when it starts.

api.system_init() applies kelpye's defaults, which enable the bundled Plugins
(editing, evil, which-key, completion) and bind the SPC leader. 
Delete that line to start from a bare core and configure everything here.
Later settings win, and describe-setting shows which file set a value.

Keys below are ported from ~/.config/emacs/lisp/init-keys.el. Commented-out
binds need a kelpye command that doesn't exist yet: each has a TODO.
"""

from kelpye.interfaces.ui.keymap import KeyBind, KeyPrefix

# Leader keys (normal and visual).
LEADER = (
    # project (telescope)
    KeyPrefix("SPC p", "project"),
    KeyBind("SPC p f", "findandpick-files"),
    KeyBind("SPC p s", "findandpick-live-grep"),

    # buffers (SPC b b is already findandpick-buffers in system-init)
    KeyBind("SPC b q", "kill-buffer"),

    # sessions (persistence)
    # TODO: implement sessions. Note SPC s is the "search" prefix in
    # system-init (SPC s s = findandpick-lines, SPC s c = evil-search-clear);
    # pick a different prefix or move those before enabling these.
    # KeyBind("SPC S", "session-load"),            # load last session
    # KeyPrefix("SPC s", "session"),
    # KeyBind("SPC s L", "session-select"),        # select session to load
    # KeyBind("SPC s s", "session-stop"),          # kill current session

    # copy related commands
    # TODO: implement a command that copies the current Buffer's file path to the clipboard.
    # KeyBind("SPC f c", "copy-file-path"),

    # LSP
    # TODO: implement LSP support (call hierarchy, references, symbols,
    # definitions, implementations, type definitions, diagnostics).
    # KeyPrefix("SPC j", "lsp"),
    # KeyBind("SPC j o", "lsp-outgoing-calls"),
    # KeyBind("SPC j i", "lsp-incoming-calls"),
    # KeyBind("SPC j r", "lsp-references"),
    # KeyBind("SPC j s", "findandpick-document-symbols"),
    # KeyBind("SPC j w", "findandpick-workspace-symbols"),
    # KeyBind("SPC j d", "lsp-goto-definition"),
    # KeyBind("SPC j I", "lsp-goto-implementation"),
    # KeyBind("SPC j t", "lsp-goto-type-definition"),
    # KeyBind("SPC j e", "findandpick-diagnostics"),

    # debugging (dap)
    # TODO: implement a debug adapter (DAP) client.
    # KeyPrefix("SPC d", "debug"),
    # KeyBind("SPC d b", "dap-breakpoint-toggle"),
    # KeyBind("SPC d B", "dap-breakpoint-remove-all"),
    # KeyBind("SPC d n", "dap-start"),             # start new debugging session
    # KeyBind("SPC d t", "dap-info"),              # toggle debugging tray
    # KeyBind("SPC d r", "dap-repl"),

    # diagnostics and lists (trouble)
    # TODO: implement diagnostics lists and a toggleable quickfix/error list.
    # KeyPrefix("SPC x", "diagnostics"),
    # KeyBind("SPC x x", "project-diagnostics"),
    # KeyBind("SPC x X", "buffer-diagnostics"),
    # KeyBind("SPC x Q", "error-list-toggle"),
    # TODO: implement a symbols outline (imenu-list) and LSP references.
    # KeyPrefix("SPC c", "code"),
    # KeyBind("SPC c s", "symbols-outline-toggle"),
    # KeyBind("SPC c l", "lsp-references"),

    # which-key
    # TODO: implement a which-key view of the Buffer's mode-local keymaps.
    # KeyBind("SPC ?", "which-key-show-mode-keys"),

    # learning (emacs-lesson skill)
    # TODO: implement a command that logs a note about something I couldn't do.
    # KeyBind("SPC h n", "usage-note"),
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
    # window splits
    KeyBind("C-a -", "split-view", {"side": "down"}),
    KeyBind("C-a _", "split-view", {"side": "right"}),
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

# Buffer cycling in normal, visual and terminal states.
BUFFER_CYCLE_KEYS = (
    KeyBind("<f1>", "previous-buffer"),
    KeyBind("<f2>", "next-buffer"),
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

from kelpye.interfaces.core_settings import AGENT_PERMISSIONS
from kelpye_core_plugins.evil.interfaces import NORMAL, VISUAL
from kelpye_core_plugins.terminal.interfaces import TERMINAL, TERMINAL_TYPE

def activate(api):
    api.system_init()

    api.values.update(AGENT_PERMISSIONS, {"agent-attach": "allow"})

    for state in (NORMAL, VISUAL):
        api.state_keymap(state).bind(*LEADER)
    api.state_keymap(NORMAL).bind(*NORMAL_KEYS)
    for state in (NORMAL, VISUAL):
        api.state_keymap(state).bind(*BUFFER_CYCLE_KEYS)
    # The terminal Plugin binds its TERMINAL Keymap at the terminal Buffer Type,
    # so bind there too: otherwise its catch-all default sends the key to the shell.
    api.at(TERMINAL_TYPE).state_keymap(TERMINAL).bind(*BUFFER_CYCLE_KEYS)
