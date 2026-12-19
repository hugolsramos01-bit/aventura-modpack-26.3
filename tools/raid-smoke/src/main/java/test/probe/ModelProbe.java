package test.probe;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.resources.Identifier;
import com.cobblemon.mod.common.client.render.models.blockbench.PosableState;
import com.cobblemon.mod.common.client.render.models.blockbench.repository.VaryingModelRepository;
import com.cobblemon.mod.common.client.render.models.blockbench.pokemon.PokemonPosableModel;
import com.cobblemon.mod.common.client.render.models.blockbench.fossil.FossilModel;
public final class ModelProbe implements ClientModInitializer {
 private boolean done;
 public void onInitializeClient(){ if(!Boolean.getBoolean("aventura.model.probe"))return; ClientTickEvents.END_CLIENT_TICK.register(c->{
 if(done||c.player==null||c.level==null)return;done=true;
 try { var repo=VaryingModelRepository.INSTANCE; for(String s:new String[]{"mew","mewtwo"}){
 var state=new com.cobblemon.mod.common.client.render.models.blockbench.FloatingState();var id=Identifier.parse("cobblemon:"+s);var model=repo.getPoser(id,state);String texture=repo.getTexture(id,state).toString();
 if(!(model instanceof PokemonPosableModel)||!texture.contains("/pokemon/"))throw new AssertionError(s+" wrong pokemon model "+model.getClass()+" texture "+texture);
 var fossilId=Identifier.parse("cobblemon:"+s+"_fetus");var fossil=repo.getPoser(fossilId,new com.cobblemon.mod.common.client.render.models.blockbench.FloatingState());String ftex=repo.getTexture(fossilId,new com.cobblemon.mod.common.client.render.models.blockbench.FloatingState()).toString();
 if(!(fossil instanceof FossilModel)||!ftex.contains("/fossils/"))throw new AssertionError(s+" wrong fossil model "+fossil.getClass()+" texture "+ftex);
 System.out.println("[MODEL PROBE] PASS "+s+" pokemon="+model.getClass().getSimpleName()+" fossil="+fossil.getClass().getSimpleName());
 }}catch(Throwable t){System.err.println("[MODEL PROBE] ERROR");t.printStackTrace();}
 }); }
}
