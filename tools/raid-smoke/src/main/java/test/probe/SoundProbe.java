package test.probe;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.resources.Identifier;

/** Opt-in, read-only sample of the sound events registered by the running client. */
public final class SoundProbe implements ClientModInitializer {
    private boolean done;

    @Override
    public void onInitializeClient() {
        if (!Boolean.getBoolean("aventura.sound.probe")) return;
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (done || client.player == null || client.level == null) return;
            done = true;
            try {
                var sounds = client.getSoundManager();
                var bottle = sounds.getSoundEvent(Identifier.parse("cobblemon:block.item_block.bottle_liquid.break"));
                var mega = sounds.getSoundEvent(Identifier.parse("cobblemon:pokemon.gengar_mega.cry"));
                var ambient = sounds.getSoundEvent(Identifier.parse("cobblemon:pokemon.bulbasaur.ambient"));
                if (bottle == null || mega == null) throw new AssertionError("Required sound event missing");
                System.out.println("[SOUND PROBE] bottle=" + bottle.getWeight() + " mega=" + mega.getWeight()
                        + " ambient=" + (ambient == null ? -1 : ambient.getWeight()));
            } catch (Throwable error) {
                System.err.println("[SOUND PROBE] ERROR");
                error.printStackTrace();
            }
        });
    }
}
