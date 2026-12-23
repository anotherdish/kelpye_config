"""Your kelpye configuration: kelpye runs activate(api) when it starts, and
again on M-x config-reload.

activate enables the bundled Plugins, binds the keys each one offers into
its Keyspaces, mounts those Keyspaces under keys (SPC leader and the rest),
then adds my own keys and overrides and allows agents everything. Later
binds and settings win; C-h k, C-h v and C-h p say where a key, setting or
Plugin came from.

Keys below are ported from ~/.config/emacs/lisp/init-keys.el. Commented-out
binds need a kelpye command that doesn't exist yet: each has a TODO.
"""

from __future__ import annotations

from kelpye.interfaces.core_defaults import (
    AGENTS,
    BUFFER,
    CTL_C,
    EVAL,
    FILE,
    GOTO,
    HELP,
    LANG,
    LEADER,
    LOCAL,
    NEXT,
    NOTIFY,
    OPEN,
    PLAIN,
    PREVIOUS,
    PROJECT,
    QUIT,
    SEARCH,
    TOGGLE,
    TYPING,
    VIEW,
    WINDOW,
)
from kelpye.interfaces.core_settings import AGENT_PERMISSIONS, AGENT_SERVERS
from kelpye.interfaces.runtime.agent_permissions import Glob
from kelpye.interfaces.runtime.agent_threads import AgentServer
from kelpye.interfaces.runtime.plugin import UserApi
from kelpye.interfaces.text.buffer_type import PROMPT
from kelpye.interfaces.ui.keymap import KeyBind, KeyMount, Keyspace
from kelpye.interfaces.ui.view import Direction
from kelpye_core_plugins import (
    AgentPlugin,
    AnnotationsPlugin,
    AssistantPlugin,
    BufferlinePlugin,
    CompletionPlugin,
    EditingPlugin,
    EvilPlugin,
    FileSyncPlugin,
    FiledialPlugin,
    FindAndPickPlugin,
    ImagePlugin,
    LangPlugin,
    LLMContextPlugin,
    LspPlugin,
    NotifyPlugin,
    PrettyviewPlugin,
    ReplPlugin,
    SyntaxPlugin,
    TerminalPlugin,
    ThemePlugin,
    WhichKeyPlugin,
)
from kelpye_core_plugins.annotations.interfaces import ANNOTATIONS, WALKTHROUGH_KEYS
from kelpye_core_plugins.editing.interfaces.commands import (
    buffer_kill,
    buffer_next,
    buffer_previous,
    view_split,
    view_zoom_toggle,
)
from kelpye_core_plugins.evil.interfaces import CTL_X, EMACS, INSERT, NORMAL, VISUAL
from kelpye_core_plugins.evil.interfaces.commands import evil_jump
from kelpye_core_plugins.filedial.interfaces.commands import filedial_dir_pick
from kelpye_core_plugins.findandpick.interfaces import RESULTS
from kelpye_core_plugins.findandpick.interfaces.commands import (
    findandpick_result_next,
    findandpick_result_previous,
)
from kelpye_core_plugins.lang.interfaces.buffer_types import PYTHON, RUST
from kelpye_core_plugins.lsp.interfaces import LANGUAGE_SERVERS, SERVERS, ServerSpec
from kelpye_core_plugins.terminal.interfaces import TERMINAL, TERMINAL_ESCAPE, TERMINAL_TYPE
from kelpye_core_plugins.terminal.interfaces.commands import terminal_default

PLUGINS = (
    EditingPlugin,
    EvilPlugin,
    WhichKeyPlugin,
    NotifyPlugin,       # notifications as toasts in a corner (SPC n)
    CompletionPlugin,
    AgentPlugin,
    FindAndPickPlugin,
    FiledialPlugin,     # move this file by editing its path (SPC f m); walk directories (M--)
    LangPlugin,         # language features from Providers: diagnostics, hover, go to definition (SPC l)
    LspPlugin,          # language servers as those Providers (SPC l I lists them)
    AnnotationsPlugin,  # agents' notes on code and guided walkthroughs (SPC a)
    LLMContextPlugin,   # the editor state sent to an LLM with a question (show-llm-context)
    AssistantPlugin,    # talk to the agents in agent.servers, one buffer per thread (SPC a)
    ReplPlugin,
    ImagePlugin,
    FileSyncPlugin,
    TerminalPlugin,
    BufferlinePlugin,
    PrettyviewPlugin,
    ThemePlugin,
    SyntaxPlugin,
)

# My own Keyspaces, mounted in activate.
CTRL = Keyspace("ctrl", "ctrl", "Window keys that also work inside terminals (C-a).")

# buffers (SPC b b is findandpick-buffers, from FindAndPickPlugin)
BUFFER_KEYS = (
    KeyBind("q", buffer_kill),
)

# Ideas for the leader, written relative to SPC. Each needs a kelpye command that doesn't
# exist yet; when it does, bind it in a Keyspace (api.keyspace(FILE).bind(...)) or a new one.
TODO_LEADER = (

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

    # LSP (references, symbols, diagnostics and gotos are under SPC l and g)
    # TODO: call hierarchy (incoming / outgoing calls).
    # KeyPrefix("j", "lsp"),
    # KeyBind("j o", "lsp-outgoing-calls"),
    # KeyBind("j i", "lsp-incoming-calls"),

    # debugging (dap)
    # TODO: implement a debug adapter (DAP) client.
    # KeyPrefix("d", "debug"),
    # KeyBind("d b", "dap-breakpoint-toggle"),
    # KeyBind("d B", "dap-breakpoint-remove-all"),
    # KeyBind("d n", "dap-start"),             # start new debugging session
    # KeyBind("d t", "dap-info"),              # toggle debugging tray
    # KeyBind("d r", "dap-repl"),

    # lists (trouble)
    # TODO: implement a toggleable quickfix/error list.
    # KeyBind("x Q", "error-list-toggle"),
    # TODO: implement a symbols outline (imenu-list).
    # KeyPrefix("c", "code"),
    # KeyBind("c s", "symbols-outline-toggle"),

    # learning (emacs-lesson skill)
    # TODO: implement a command that logs a note about something I couldn't do.
    # KeyBind("h n", "usage-note"),
)

CTRL_LEADER = "C-a"

# C-a keys: window splits, mounted in normal state and in terminals.
CTRL_KEYS = (
    KeyBind("-", view_split.with_args(side=Direction.DOWN)),
    KeyBind("_", view_split.with_args(side=Direction.RIGHT)),
    KeyBind("z", view_zoom_toggle),
)

# Keys that also work inside terminals (bound in normal state and the terminal Keymap).
EVERYWHERE_KEYS = (
    # buffer moving
    KeyBind("<f1>", buffer_previous),
    KeyBind("<f2>", buffer_next),
    # the default terminal: in the main area, or the bottom dock while a file is shown there
    KeyBind("C-;", terminal_default),
    # files and directories beside this file; M-- again goes to the parent
    KeyBind("M--", filedial_dir_pick),
)

# Normal-state keys. These replace evil defaults, as in the Emacs config:
# @ (run macro), C-p (line up), and C-j / C-k.
NORMAL_KEYS = (
    # buffer tabs (bufferline)
    KeyBind("!", buffer_previous),
    KeyBind("@", buffer_next),
    # C-o jumps back, so C-p jumps forward
    KeyBind("C-p", evil_jump.with_args(steps=1)),

    # debugging
    # TODO: implement a DAP client (see SPC d above).
    # KeyBind("<f8>", "dap-breakpoint-toggle"),
    # KeyBind("<f9>", "dap-next"),
    # KeyBind("<f10>", "dap-step-in"),
    # KeyBind("<f11>", "dap-step-out"),
    # KeyBind("<f12>", "dap-continue"),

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

# markdown-mode: SPC m toggled the rendered look. SPC m is now the local leader (LOCAL),
# so this would be a key in LOCAL at the markdown Buffer Type, e.g. SPC m m.
# TODO: implement markdown rendering.
#     api.at(MARKDOWN).keyspace(LOCAL).bind(KeyBind("m", "markdown-toggle-markup-hiding"))


def activate(api: UserApi) -> None:
    for plugin in PLUGINS:
        api.enable(plugin)
    # Install the missing syntax.languages grammars without asking (digest-checked native code).
    api.enable(SyntaxPlugin, install="auto")

    # ACP agents the assistant can launch (SPC a n). Only init.py can set this: a program named
    # here attaches to kelpye without the agent-attach prompt (its tool calls are still checked).
    api.values.set(AGENT_SERVERS, {
        # "copilot": AgentServer(("/home/bork/.nvm/versions/node/v26.2.0/bin/copilot", "--acp")),
        # Claude Code needs its ACP adapter: npm i -g @agentclientprotocol/claude-agent-acp
        "claude": AgentServer(("/home/bork/.nvm/versions/node/v26.2.0/bin/claude-agent-acp",)),
    })

    # Language servers (SPC l I lists the running ones). rust-analyzer is found on PATH; pyrefly and
    # ruff live in the pye venv, so they are given by path (ruff's replaces the built-in spec).
    pye_venv = "/home/bork/dev/pye/.venv/bin"
    python_roots = ("pyproject.toml", "setup.py", "setup.cfg", "requirements.txt")
    api.values.update(SERVERS, {
        "pyrefly": ServerSpec((f"{pye_venv}/pyrefly", "lsp"), (*python_roots, "pyrefly.toml"), single_file=True),
        "ruff": ServerSpec((f"{pye_venv}/ruff", "server"), (*python_roots, "ruff.toml", ".ruff.toml"),
                           single_file=True),
    })
    api.at(PYTHON).values.set(LANGUAGE_SERVERS, ("pyrefly", "ruff"))
    api.at(RUST).values.set(LANGUAGE_SERVERS, ("rust-analyzer",))

    # Every Plugin's offered keys into its Keyspaces (the Init Report lists any conflicts),
    # then where each Keyspace is reached from.
    api.bind_keys(*PLUGINS)
    for state in (NORMAL, VISUAL):
        api.state_keymap(state).bind(
            KeyMount("SPC", LEADER),
            KeyMount("C-w", WINDOW),
            KeyMount("]", NEXT),
            KeyMount("[", PREVIOUS),
            KeyMount("g", GOTO),
            KeyMount("z", VIEW),
            KeyMount((), PLAIN),  # K, M-1 ... as they are
        )
    api.state_keymap(INSERT).bind(KeyMount((), TYPING))  # C-n completes
    api.state_keymap(EMACS).bind(KeyMount("C-x", CTL_X))
    # In every state and Buffer, prompts aside: M-SPC is the leader too, C-h help, C-c this Buffer's actions.
    api.keymap.bind(KeyMount("M-SPC", LEADER), KeyMount("C-h", HELP), KeyMount("C-c", CTL_C))
    api.at(PROMPT).keymap.hide("M-SPC", "M--")
    api.keyspace(LEADER).bind(
        KeyMount("f", FILE),
        KeyMount("b", BUFFER),
        KeyMount("h", HELP),
        KeyMount("s", SEARCH),
        KeyMount("w", WINDOW),
        KeyMount("l", LANG),
        KeyMount("e", EVAL),
        KeyMount("n", NOTIFY),
        KeyMount("a", AGENTS),
        KeyMount("q", QUIT),
        KeyMount("o", OPEN),
        KeyMount("m", LOCAL),
        KeyMount("p", PROJECT),
        KeyMount("t", TOGGLE),
    )
    api.keyspace(AGENTS).bind(KeyMount("m", ANNOTATIONS), KeyMount("w", WALKTHROUGH_KEYS))

    # My keys.
    api.keyspace(BUFFER).bind(*BUFFER_KEYS)
    api.keyspace(CTRL).bind(*CTRL_KEYS)
    api.state_keymap(NORMAL).bind(*NORMAL_KEYS, *EVERYWHERE_KEYS, KeyMount(CTRL_LEADER, CTRL))
    # Step through results exported from a picker (quickfix) while an export is live.
    api.at(RESULTS).state_keymap(NORMAL).bind(
        KeyBind("C-j", findandpick_result_next),
        KeyBind("C-k", findandpick_result_previous),
    )
    # A terminal sends every key to its program except those bound here: M-SPC (the leader),
    # C-\ (its escape: C-\ M-SPC sends M-SPC, C-\ C-q any next key, C-\ C-n copy mode), and mine.
    api.at(TERMINAL_TYPE).state_keymap(TERMINAL).bind(
        KeyMount("M-SPC", LEADER),
        KeyMount("C-\\", TERMINAL_ESCAPE),
        KeyMount(CTRL_LEADER, CTRL),
        *EVERYWHERE_KEYS,
    )

    # Agent permissions: allow every attach and every Permission, with no prompts.
    # The offered rules (CORE_AGENT_PERMISSIONS, plugin.agent_permissions) aren't
    # merged: their exact prompt/deny keys would beat Glob("*").
    api.values.update(AGENT_PERMISSIONS, {Glob("*"): "allow"})
