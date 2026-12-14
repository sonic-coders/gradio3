<script lang="ts">
	export let margin: boolean = true;
</script>

<div class="loader" class:margin role="status" aria-label="Loading">
	<svg viewBox="0 0 50 50" fill="none" xmlns="http://www.w3.org/2000/svg">
		<circle class="track" cx="25" cy="25" r="20" />
		<circle class="arc" cx="25" cy="25" r="20" />
	</svg>
</div>

<style>
	.loader {
		z-index: var(--layer-2);
		display: flex;
		align-items: center;
		justify-content: center;
	}

	.margin {
		margin: var(--size-4);
	}

	svg {
		width: var(--size-12);
		height: var(--size-12);
		animation: rotate 1.4s linear infinite;
	}

	circle {
		fill: none;
		stroke-width: 4;
		stroke-linecap: round;
		transform-origin: center;
	}

	.track {
		stroke: var(--loader-color);
		opacity: 0.2;
	}

	.arc {
		stroke: var(--loader-color);
		stroke-dasharray: 1, 150;
		stroke-dashoffset: 0;
		animation: dash 1.4s ease-in-out infinite;
	}

	@keyframes rotate {
		100% {
			transform: rotate(360deg);
		}
	}

	@keyframes dash {
		0% {
			stroke-dasharray: 1, 150;
			stroke-dashoffset: 0;
		}
		50% {
			stroke-dasharray: 90, 150;
			stroke-dashoffset: -35;
		}
		100% {
			stroke-dasharray: 90, 150;
			stroke-dashoffset: -124;
		}
	}

	@media (prefers-reduced-motion: reduce) {
		svg {
			animation-duration: 3s;
		}
	}
</style>
