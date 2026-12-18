-- fe7_bridge.lua
-- Project-local control bridge for mGBA 0.10.5 (GBA / Fire Emblem: The Blazing Blade).
-- Loaded once through mGBA's Scripting prompt. It exposes a small localhost-only
-- JSON-lines server used by tools/fe7ctl.py for input, screenshots, savestates
-- and read-only memory inspection. It deliberately exposes no memory writes
-- and no cheat functions: all gameplay is driven through the normal GBA buttons.

package.path = "F:/autoFE/tools/mgba-bridge/?.lua;" .. package.path
local json = require("json")

local HOST = "127.0.0.1"
local PORT = 8765

local KEY_BIT = {
    A = 0, B = 1, Select = 2, Start = 3,
    Right = 4, Left = 5, Up = 6, Down = 7,
    R = 8, L = 9,
}

local CAPS
local advance_one

local function detect_caps()
    local function has(name) return type(emu[name]) == "function" end
    CAPS = {
        runFrame       = has("runFrame"),
        step           = has("step"),
        reset          = has("reset"),
        screenshot     = has("screenshot"),
        setKeys        = has("setKeys"),
        saveStateFile  = has("saveStateFile"),
        loadStateFile  = has("loadStateFile"),
        readRange      = has("readRange"),
        getGameTitle   = has("getGameTitle"),
        getGameCode    = has("getGameCode"),
        currentFrame   = has("currentFrame"),
        platform       = has("platform"),
    }
    if CAPS.step then advance_one = function() emu:step() end
    elseif CAPS.runFrame then advance_one = function() emu:runFrame() end
    end
    console:log("[fe7-bridge] capabilities probed; runFrame=" .. tostring(CAPS.runFrame))
end

local function require_cap(name)
    if not CAPS then error("no ROM loaded - capabilities not yet detected") end
    if not CAPS[name] then error("emu:" .. name .. " not available on this build") end
end

-- ---------------------------------------------------------------------------
-- Input queue: every record is held for `hold` frames, then all keys are
-- released for `release` frames. This gives a clean edge between presses.
-- ---------------------------------------------------------------------------
local press_queue = {}
local active

local function queue_record(rec)
    local bits = 0
    local buttons = rec.buttons or rec.keys
    if type(buttons) ~= "table" then error("buttons must be an array of names") end
    for _, name in ipairs(buttons) do
        local b = KEY_BIT[name]
        if not b then error("unknown key: " .. tostring(name)) end
        bits = bits | (1 << b)
    end
    local hold = math.floor(tonumber(rec.frames or rec.hold or 3))
    local release = math.floor(tonumber(rec.release_frames or rec.release or 6))
    if hold < 1 then hold = 1 end
    if release < 0 then release = 0 end
    if hold > 3600 or release > 3600 then error("input duration too large") end
    table.insert(press_queue, { bits = bits, hold = hold, release = release })
    return hold + release
end

local function cmd_press(p)
    require_cap("setKeys")
    local total = queue_record(p)
    return { queued = true, queue_size = #press_queue + (active and 1 or 0), frames = total }
end

local function cmd_press_many(p)
    require_cap("setKeys")
    local steps = assert(p.steps, "steps required")
    if type(steps) ~= "table" then error("steps must be an array") end
    if #steps > 1000 then error("too many steps in one request") end
    local total = 0
    for _, rec in ipairs(steps) do
        total = total + queue_record(rec)
    end
    return { queued = #steps, queue_size = #press_queue + (active and 1 or 0), frames = total }
end

local function cmd_clear_input()
    press_queue = {}
    active = nil
    if CAPS and CAPS.setKeys then emu:setKeys(0) end
    return true
end

local function cmd_get_queue()
    local active_info = nil
    if active then
        active_info = { hold_remaining = active.hold_remaining, release_remaining = active.release_remaining }
    end
    return {
        queue = #press_queue,
        active = active_info,
        frame = CAPS and CAPS.currentFrame and emu:currentFrame() or nil,
    }
end

-- ---------------------------------------------------------------------------
-- Observation, savestate, read-only memory access
-- ---------------------------------------------------------------------------
local function cmd_get_info()
    if not CAPS then return { rom_loaded = false } end
    return {
        rom_loaded = true,
        title = CAPS.getGameTitle and emu:getGameTitle() or nil,
        code = CAPS.getGameCode and emu:getGameCode() or nil,
        frame = CAPS.currentFrame and emu:currentFrame() or nil,
        platform = CAPS.platform and emu:platform() or nil,
        capabilities = CAPS,
    }
end

local function cmd_screenshot(p)
    require_cap("screenshot")
    local path = assert(p.path, "path required")
    emu:screenshot(path)
    return { path = path }
end

local function cmd_save_state(p)
    require_cap("saveStateFile")
    local path = assert(p.path, "path required")
    local ok = emu:saveStateFile(path)
    if not ok then error("saveStateFile returned false: " .. tostring(path)) end
    return { path = path }
end

local function cmd_load_state(p)
    require_cap("loadStateFile")
    local path = assert(p.path, "path required")
    local ok = emu:loadStateFile(path)
    if not ok then error("loadStateFile returned false: " .. tostring(path)) end
    press_queue = {}
    active = nil
    if CAPS and CAPS.setKeys then emu:setKeys(0) end
    return { path = path }
end

local function cmd_read_mem(p)
    require_cap("readRange")
    local addr = assert(p.address, "address required")
    local len = math.floor(assert(p.length, "length required"))
    if len < 1 or len > 65536 then error("length must be 1..65536") end
    local raw = emu:readRange(addr, len)
    if not raw or #raw < len then error("short read at " .. tostring(addr)) end
    local hex = raw:gsub(".", function(c) return string.format("%02x", c:byte()) end)
    return { address = addr, length = len, hex = hex }
end

local function cmd_reset()
    require_cap("reset")
    press_queue = {}
    active = nil
    emu:reset()
    return true
end

local function cmd_ping()
    return "pong"
end

-- Explicit graceful disconnect: LuaSocket does not reliably report a peer's
-- FIN via hasdata() in this mGBA build, so closed one-shot clients used to
-- linger in CLOSE_WAIT and stay in `clients` forever (every frame polled
-- them, gradually slowing the emulator). fe7ctl now sends this before close.
local function cmd_bye()
    return true
end

local HANDLERS = {
    ping = cmd_ping,
    bye = cmd_bye,
    get_info = cmd_get_info,
    press_buttons = cmd_press,
    press_many = cmd_press_many,
    clear_input = cmd_clear_input,
    get_queue = cmd_get_queue,
    screenshot = cmd_screenshot,
    save_state = cmd_save_state,
    load_state = cmd_load_state,
    read_mem = cmd_read_mem,
    reset = cmd_reset,
}

local function dispatch(cmd)
    if not cmd.method then
        return nil, { code = -32600, message = "missing method field" }
    end
    local handler = HANDLERS[cmd.method]
    if not handler then
        return nil, { code = -32601, message = "unknown method: " .. cmd.method }
    end
    local ok, result = pcall(handler, cmd.params or {})
    if not ok then
        return nil, { code = -32603, message = tostring(result) }
    end
    return result, nil
end

local function process_buffer(c)
    while true do
        local nl = c.buf:find("\n", 1, true)
        if not nl then break end
        local line = c.buf:sub(1, nl - 1)
        c.buf = c.buf:sub(nl + 1)
        if #line > 0 then
            local parse_ok, cmd = pcall(json.decode, line)
            local response
            if parse_ok and type(cmd) == "table" then
                local result, rpc_err = dispatch(cmd)
                if rpc_err then
                    response = { id = cmd.id, error = rpc_err }
                else
                    response = { id = cmd.id, result = result }
                end
            else
                response = { id = nil, error = { code = -32700, message = "parse error" } }
            end
            c.sock:send(json.encode(response) .. "\n")
            if cmd.method == "bye" then
                c.bye = true
                break
            end
        end
    end
end

local server = assert(socket.tcp(), "socket.tcp() failed")
assert(server:bind(HOST, PORT), "bind failed - port " .. PORT .. " may already be in use")
assert(server:listen(), "listen failed")

local clients = {}
-- Diagnostics: number of currently connected bridge clients.
HANDLERS.stats = function()
    return { clients = #clients, queue = #press_queue, active = active ~= nil }
end

callbacks:add("frame", function()
    if not CAPS then detect_caps() end

    if active then
        if active.hold_remaining > 0 then
            emu:setKeys(active.bits)
            active.hold_remaining = active.hold_remaining - 1
        elseif active.release_remaining > 0 then
            emu:setKeys(0)
            active.release_remaining = active.release_remaining - 1
        else
            active = nil
        end
    end
    if not active and #press_queue > 0 then
        local rec = table.remove(press_queue, 1)
        active = { bits = rec.bits, hold_remaining = rec.hold, release_remaining = rec.release }
        emu:setKeys(active.bits)
        active.hold_remaining = active.hold_remaining - 1
    end

    server:poll()
    local client = server:accept()
    if client then
        console:log("[fe7-bridge] client connected")
        table.insert(clients, { sock = client, buf = "" })
    end

    local i = 1
    while i <= #clients do
        local c = clients[i]
        c.sock:poll()
        if c.sock:hasdata() then
            local ok, data = pcall(function() return c.sock:receive(16384) end)
            if ok and data and #data > 0 then
                c.buf = c.buf .. data
                process_buffer(c)
                if c.bye then
                    pcall(function() c.sock:close() end)
                    table.remove(clients, i)
                else
                    i = i + 1
                end
            elseif ok and data == nil then
                console:log("[fe7-bridge] client disconnected")
                table.remove(clients, i)
            else
                console:log("[fe7-bridge] receive error: " .. tostring(data))
                table.remove(clients, i)
            end
        else
            i = i + 1
        end
    end
end)

console:log(string.format("[fe7-bridge] listening on %s:%d", HOST, PORT))
