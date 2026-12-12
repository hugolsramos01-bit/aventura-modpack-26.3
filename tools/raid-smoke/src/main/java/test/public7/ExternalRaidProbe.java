package test.public7;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.client.input.MouseButtonEvent;
import net.minecraft.client.input.MouseButtonInfo;
import com.mojang.blaze3d.platform.InputConstants;
import com.cobblemon.mod.common.client.CobblemonClient;
import com.cobblemon.mod.common.client.gui.battle.BattleGUI;
import com.cobblemon.mod.common.client.gui.battle.subscreen.BattleGeneralActionSelection;
import com.cobblemon.mod.common.client.gui.battle.subscreen.BattleMoveSelection;
import com.necro.raid.dens.common.client.gui.RaidDenGuiManager;
import com.necro.raid.dens.common.client.gui.screens.RaidRewardOverlay;
import com.necro.raid.dens.common.network.RaidDenNetworkMessages;
public final class ExternalRaidProbe implements ClientModInitializer {
 private int phase=0,ticks=0,lastAction=0,attacks=0;
 private final BlockPos den=new BlockPos(-5,63,11);
 @Override public void onInitializeClient() { if (!Boolean.getBoolean("aventura.external.probe")) return; ClientTickEvents.END_CLIENT_TICK.register(client -> {
  if(client.player==null||client.level==null||client.gameMode==null) return;
  var server = client.getCurrentServer();
  if (server == null || !"127.0.0.1:25642".equals(server.ip)) return;
  ticks++; if(ticks<200 || ticks-lastAction<30) return;
  try {
   String dim=client.level.dimension().identifier().toString();
   if (phase==0 && CobblemonClient.INSTANCE.getStorage().getParty().get(1)!=null) {
    client.player.connection.sendCommand("execute in minecraft:overworld run tp @s -5 63 8"); phase=1; lastAction=ticks; System.out.println("[EXTERNAL RAID] positioned");
   } else if(phase==1) {
    client.player.connection.sendCommand("crd dens -5 63 11 boss cobblemonraiddens:zubat"); phase=2; lastAction=ticks; System.out.println("[EXTERNAL RAID] requested den");
   } else if(phase==2 && client.level.getBlockState(den).is(com.necro.raid.dens.common.blocks.ModBlocks.RAID_CRYSTAL_BLOCK.value())) {
    client.gameMode.useItemOn(client.player,InteractionHand.MAIN_HAND,new BlockHitResult(Vec3.atCenterOf(den),Direction.UP,den,false)); phase=3;lastAction=ticks;System.out.println("[EXTERNAL RAID] interacted den");
   } else if(phase==3 && dim.equals("cobblemonraiddens:raid_dimension")) {
    phase=4;lastAction=ticks;System.out.println("[EXTERNAL RAID] entered den");
   } else if(phase==4) {
    var boss=java.util.stream.StreamSupport.stream(client.level.entitiesForRendering().spliterator(),false).filter(e -> e instanceof com.cobblemon.mod.common.entity.pokemon.PokemonEntity && ((com.necro.raid.dens.common.util.IRaidAccessor)e).crd_isRaidBoss()).findFirst().orElse(null);
    if(boss==null) return;
    var pokemon=CobblemonClient.INSTANCE.getStorage().getParty().get(1);if(pokemon==null)return;
    client.player.lookAt(net.minecraft.commands.arguments.EntityAnchorArgument.Anchor.EYES,boss.position().add(0,boss.getBbHeight()/2,0));
    CobblemonClient.INSTANCE.getStorage().switchToPokemon(pokemon.getUuid());
    com.cobblemon.mod.common.client.keybind.keybinds.PartySendBinding.INSTANCE.onRelease();
    phase=5;lastAction=ticks;System.out.println("[EXTERNAL RAID] challenged boss");
   } else if(phase==5 && RaidDenGuiManager.hasQueue() && RaidDenGuiManager.getNext() instanceof RaidRewardOverlay) {
    RaidDenNetworkMessages.REWARD_RESPONSE.accept(false); phase=6; lastAction=ticks; System.out.println("[EXTERNAL RAID] reward response sent after attacks="+attacks);
   } else if(phase==5 && client.gui.screen() instanceof BattleGUI gui && gui.getCurrentActionSelection() instanceof BattleGeneralActionSelection select && CobblemonClient.INSTANCE.getBattle()!=null && CobblemonClient.INSTANCE.getBattle().getMustChoose()) {
    var fight=select.getTiles().stream().filter(t->t.getResource().equals(BattleGUI.Companion.getFightResource())).findFirst().orElseThrow();
    gui.mouseClicked(new MouseButtonEvent(fight.getX()+8,fight.getY()+8,new MouseButtonInfo(InputConstants.MOUSE_BUTTON_LEFT,0)),false);lastAction=ticks;System.out.println("[EXTERNAL RAID] fight selected");
   } else if(phase==5 && client.gui.screen() instanceof BattleGUI gui && gui.getCurrentActionSelection() instanceof com.cobblemon.mod.common.client.gui.battle.subscreen.BattleTargetSelection select) {
    var tile=select.getTargetTiles().stream().filter(t->t.getSelectable()).findFirst().orElseThrow();gui.mouseClicked(new MouseButtonEvent(tile.getX()+8,tile.getY()+8,new MouseButtonInfo(InputConstants.MOUSE_BUTTON_LEFT,0)),false);lastAction=ticks;System.out.println("[EXTERNAL RAID] target selected");
   } else if(phase==5 && client.gui.screen() instanceof BattleGUI gui && gui.getCurrentActionSelection() instanceof BattleMoveSelection select) {
    var tile=select.getMoveTiles().get(0);gui.mouseClicked(new MouseButtonEvent(tile.getX()+10,tile.getY()+8,new MouseButtonInfo(InputConstants.MOUSE_BUTTON_LEFT,0)),false);attacks++;lastAction=ticks;System.out.println("[EXTERNAL RAID] attack "+attacks);
   }
  } catch(Throwable t) {phase=99;System.err.println("[EXTERNAL RAID] ERROR");t.printStackTrace();}
 }); }
}
