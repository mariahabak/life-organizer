/** @type {import('next').NextConfig} */
const nextConfig = {
  swcMinify: false,
  experimental: {
    swcPlugins: [],
    serverComponentsExternalPackages: [],
  },
  // FORCE Next.js to use WASM instead of SWC — fixes Windows/OneDrive errors
  forceSwcTransforms: false,
};

export default nextConfig;
