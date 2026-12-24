
local ok, err = pcall(function()
  -- unit structs: move Darin (enemy0) to 1,1 and Lyn (player2) to 12,2
  emu:write8(0x0202CEC0 + 0x10, 1); emu:write8(0x0202CEC0 + 0x11, 1)
  emu:write8(0x0202BD50 + 2*72 + 0x10, 12); emu:write8(0x0202BD50 + 2*72 + 0x11, 2)
  -- unit map: row7[9] was Lyn(0x03) -> clear ; row2[12] was Darin(0x81) -> Lyn(0x03); row1[1] -> Darin(0x81)
  emu:write8(33744193, 0)
  emu:write8(33744076, 3)
  emu:write8(33744041, 0x81)
end)
print("cheat2_apply", ok, err)
