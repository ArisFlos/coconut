<script setup lang="ts">
</script>

<template>
  <div class="pixel-shop-scene">
    <div class="shop-title">
      <span class="shop-star">★</span>
      像素书屋
      <span class="shop-star">★</span>
    </div>
    <div class="shop-building">
      <div class="shop-roof">
        <div class="roof-tile" v-for="i in 8" :key="'rt'+i"></div>
      </div>
      <div class="shop-awning">
        <div class="awning-stripe" v-for="i in 10" :key="'as'+i"></div>
        <div class="awning-text">BOOKS</div>
      </div>
      <div class="shop-facade">
        <div class="shop-window">
          <div class="window-cross-h"></div>
          <div class="window-cross-v"></div>
          <div class="window-glow"></div>
        </div>
        <div class="shop-door">
          <div class="door-handle"></div>
          <div class="door-sign">OPEN</div>
        </div>
        <div class="shop-sign">书</div>
      </div>
      <div class="shop-base">
        <div class="base-brick" v-for="i in 6" :key="'bb'+i"></div>
      </div>
    </div>
    <div class="shop-ground">
      <div class="ground-pixel" v-for="i in 5" :key="'gp'+i"></div>
    </div>
    <div class="shop-bush bush-left"></div>
    <div class="shop-bush bush-right"></div>
    <div class="shop-lamp">
      <div class="lamp-pole"></div>
      <div class="lamp-head">
        <div class="lamp-glow"></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pixel-shop-scene {
  position: relative;
  width: 100%;
  height: 100%;
  min-height: 160px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-end;
  padding-bottom: 8px;
}

.shop-title {
  font-family: var(--pixel-font);
  font-size: 8px;
  color: var(--pixel-dark);
  margin-bottom: 8px;
  letter-spacing: 2px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.shop-star {
  color: var(--pixel-yellow);
  font-size: 12px;
  animation: starTwinkle 1.5s steps(2) infinite;
}

@keyframes starTwinkle {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}

.shop-building {
  position: relative;
  width: 160px;
}

.shop-roof {
  display: flex;
  justify-content: center;
  gap: 0;
  height: 16px;
  margin-bottom: 0;
}

.roof-tile {
  width: 20px;
  height: 16px;
  background: var(--pixel-coral);
  border: 2px solid var(--pixel-border);
  margin-left: -1px;
}
.roof-tile:first-child { margin-left: 0; }

.shop-awning {
  position: relative;
  display: flex;
  height: 20px;
  border: 2px solid var(--pixel-border);
  overflow: hidden;
}

.awning-stripe {
  flex: 1;
  height: 100%;
}
.awning-stripe:nth-child(odd) {
  background: #fff;
}
.awning-stripe:nth-child(even) {
  background: var(--pixel-coral);
}

.awning-text {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--pixel-font);
  font-size: 7px;
  color: var(--pixel-dark);
  text-shadow:
    1px 1px 0 #fff,
    -1px -1px 0 #fff;
}

.shop-facade {
  position: relative;
  height: 72px;
  background: var(--pixel-yellow-light);
  border: 2px solid var(--pixel-border);
  border-top: none;
  display: flex;
  align-items: center;
  justify-content: space-around;
  padding: 8px;
}

.shop-window {
  position: relative;
  width: 36px;
  height: 36px;
  background: var(--pixel-cream);
  border: 3px solid var(--pixel-border);
  overflow: hidden;
}

.window-cross-h {
  position: absolute;
  top: 50%;
  left: 0;
  right: 0;
  height: 3px;
  background: var(--pixel-border);
  transform: translateY(-50%);
}

.window-cross-v {
  position: absolute;
  left: 50%;
  top: 0;
  bottom: 0;
  width: 3px;
  background: var(--pixel-border);
  transform: translateX(-50%);
}

.window-glow {
  position: absolute;
  inset: 6px;
  background: rgba(255, 217, 61, 0.3);
  animation: windowGlow 2s steps(2) infinite alternate;
}

@keyframes windowGlow {
  0% { opacity: 0.3; }
  100% { opacity: 0.7; }
}

.shop-door {
  position: relative;
  width: 34px;
  height: 48px;
  background: #8B6914;
  border: 3px solid var(--pixel-border);
  display: flex;
  align-items: flex-end;
  justify-content: center;
  margin-top: 8px;
}

.door-handle {
  position: absolute;
  right: 5px;
  top: 50%;
  width: 6px;
  height: 6px;
  background: var(--pixel-yellow);
  border: 2px solid var(--pixel-border);
  transform: translateY(-50%);
}

.door-sign {
  font-family: var(--pixel-font);
  font-size: 5px;
  color: var(--pixel-cream);
  margin-bottom: 4px;
  letter-spacing: 1px;
}

.shop-sign {
  position: absolute;
  top: -44px;
  right: 12px;
  width: 28px;
  height: 28px;
  background: var(--pixel-orange);
  border: 3px solid var(--pixel-border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--pixel-font-cn);
  font-size: 14px;
  color: #fff;
  font-weight: bold;
}

.shop-base {
  display: flex;
  height: 10px;
  border: 2px solid var(--pixel-border);
  border-top: none;
  background: #C4A882;
}

.base-brick {
  flex: 1;
  height: 100%;
  border-right: 1px solid rgba(0,0,0,0.1);
}

.shop-ground {
  display: flex;
  gap: 12px;
  margin-top: 2px;
}

.ground-pixel {
  width: 6px;
  height: 6px;
  background: #8B7355;
  border: 1px solid var(--pixel-border);
}

.shop-bush {
  position: absolute;
  bottom: 14px;
  width: 28px;
  height: 20px;
  background: #6B8E4E;
  border: 2px solid var(--pixel-border);
  border-radius: 8px 8px 0 0;
}

.bush-left {
  left: calc(50% - 110px);
}

.bush-right {
  right: calc(50% - 110px);
}

.shop-lamp {
  position: absolute;
  left: calc(50% + 90px);
  bottom: 20px;
}

.lamp-pole {
  width: 3px;
  height: 28px;
  background: var(--pixel-border);
  margin: 0 auto;
}

.lamp-head {
  width: 14px;
  height: 10px;
  background: var(--pixel-yellow);
  border: 2px solid var(--pixel-border);
  border-bottom: none;
  position: relative;
  margin-left: -5px;
}

.lamp-glow {
  position: absolute;
  bottom: -3px;
  left: -4px;
  width: 18px;
  height: 6px;
  background: rgba(255, 217, 61, 0.5);
  border-radius: 50%;
  animation: lampGlow 2s steps(2) infinite alternate;
}

@keyframes lampGlow {
  0% { opacity: 0.4; }
  100% { opacity: 0.9; }
}
</style>
