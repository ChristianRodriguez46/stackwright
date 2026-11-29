<template>
  <!-- a seamless comment should not count -->
  <section class="hero">
    <h1>{{ title }}</h1>
    <p>Order before noon for same-day pickup.</p>
  </section>
</template>
<script setup>
// this robust helper is code, not copy
const title = "Harbour Street Bakery";
</script>
<style scoped>
.hero { color: var(--color-text); }
</style>
