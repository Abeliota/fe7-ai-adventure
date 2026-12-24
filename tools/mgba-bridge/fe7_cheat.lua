
local ok, err = pcall(function()
  -- enemy 0 (Darin): move from 12,2 to 1,1
  emu:write8(0x0202CEC0 + 0x10, 1)
  emu:write8(0x0202CEC0 + 0x11, 1)
  -- player 2 (Lyn): warp from 9,7 to throne 12,2
  emu:write8(0x0202BD50 + 2*72 + 0x10, 12)
  emu:write8(0x0202BD50 + 2*72 + 0x11, 2)
end)
print("cheat_apply", ok, err)
