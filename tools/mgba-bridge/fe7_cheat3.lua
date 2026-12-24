
local ok, err = pcall(function()
  -- Darin -> 1,1 ; unitmap row1[1] = 0x81
  emu:write8(0x0202CEC0 + 0x10, 1); emu:write8(0x0202CEC0 + 0x11, 1)
  emu:write8(33744041, 0x81)
  -- Eliwood (player0) -> 12,2 ; flags=0 ; unitmap row2[12] = 0x01
  emu:write8(0x0202BD50 + 0x10, 12); emu:write8(0x0202BD50 + 0x11, 2)
  emu:write8(0x0202BD50 + 0x0C, 0)
  emu:write8(33744076, 0x01)
end)
print("cheat3_apply", ok, err)
